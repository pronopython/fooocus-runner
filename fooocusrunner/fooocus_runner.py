##############################################################################################
#
# FooocusRunner - automate and batch process the AI tool "Fooocus"
#
# For updates see git-repo at
# https://github.com/pronopython/fooocus-runner
#
##############################################################################################
#
# Copyright (C) PronoPython
#
# Contact me at pronopython@proton.me
#
# This program is free software: you can redistribute it and/or modify it
# under the terms of the GNU General Public License as published by the
# Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.
#
##############################################################################################
#

import os
from time import sleep
import random
import yaml
import argparse

from fooocusrunner.config_file_handler import ConfigFileHandler
from fooocusrunner.dialog_wrapper import Dialog_xy
from fooocusrunner.fooocus_adapter.fooocus_gradio_constants import (
    FooocusGradioConstants,
)
from fooocusrunner.fooocus_adapter.fooocus_server import FooocusServer
from fooocusrunner.input_images.image_handler import ImageHandler
from fooocusrunner.fooocus_adapter.prompt import Prompt

from timeit import default_timer as timer
from datetime import timedelta

import sys

from fooocusrunner.jobs.job import Job
from fooocusrunner.jobs.job_loader import JobLoader
from fooocusrunner.prompt_expander.prompt_expander import PromptExpander
from fooocusrunner.scheduler.simple_scheduler import SimpleScheduler


class FooocusRunner:

    def __init__(self):
        self.job_loader = None
        self.fooocus_server = None

    def main(self):

        start_time = timer()

        job_file_dir = None
        job_list_file = None
        silent = False

        parser = argparse.ArgumentParser()
        parser.add_argument("job_file_dir", type=str)
        parser.add_argument("job_list_file", type=str, nargs="?")
        parser.add_argument("-s", action="store_true", help="silent")
        parser.add_argument("-v", action="store_true", help="verbose")
        parser.add_argument("-m", action="store_true", help="analyse models")
        parser.add_argument(
            "-n", type=int, nargs="?", default=1, help="number of pictures per jobfile"
        )
        parser.add_argument("-g", type=int, nargs="?", help="generations per full run")
        args = parser.parse_args()

        job_file_dir = args.job_file_dir
        job_list_file = args.job_list_file
        silent = args.s
        just_analyse_models = args.m
        number_of_pictures = args.n
        verbose = args.v

        generate_job_list_file = False
        if job_list_file != None:
            generate_job_list_file = not os.path.isfile(job_list_file)
            print("Job list file:", job_list_file)

        configFileHandler = ConfigFileHandler()
        self.config_file = configFileHandler.load_config("fooocus_runner_config.yaml")
        if self.config_file == None:
            print("Config file fooocus_runner_config.yaml missing or empty!")
            sys.exit(1)
        if "fooocus_output_dir" not in self.config_file.keys():
            print("fooocus_output_dir missing in fooocus_runner_config.yaml")
            sys.exit(1)
        if self.config_file["fooocus_output_dir"] == "":
            print("Please specify fooocus_output_dir in fooocus_runner_config.yaml")
            sys.exit(1)

        output_format = None
        if "output_format" in self.config_file.keys():
            output_format = self.config_file["output_format"]

        self.job_loader = JobLoader()

        self.job_loader.load_jobs([job_file_dir])

        for job in self.job_loader.jobs:
            if job.is_preset_key_present("rating"):
                stars = job.get_preset("rating")
                if stars == 0:
                    job.chance = 5
                elif stars == 1:
                    job.chance = 10
                elif stars == 2:
                    job.chance = 30
                elif stars == 3:
                    job.chance = 65
                elif stars == 4:
                    job.chance = 80
                elif stars == 5:
                    job.chance = 100
            else:
                job.chance = 50

        job_filenames = []
        if generate_job_list_file:

            for job in self.job_loader.jobs:
                job_filenames.append(job.filename)
            with open(job_list_file, "w") as yaml_file:
                yaml.dump(job_filenames, yaml_file, default_flow_style=False)
            print("Written new job file:", job_list_file)
            sys.exit(0)
        elif job_list_file != None:
            with open(job_list_file, "r") as stream:
                yaml_data = yaml.safe_load_all(stream)
                job_filenames = list(yaml_data)[0]
                if verbose:
                    print("Only using Jobs:", job_filenames)

        for allowed_job in job_filenames:
            allowed_job_name = ""
            allowed_job_settings = {}
            if isinstance(allowed_job, str):
                allowed_job_name = allowed_job
            elif isinstance(allowed_job, dict):
                allowed_job_name = list(allowed_job.keys())[0]
                allowed_job_settings = allowed_job.copy()
                allowed_job_settings.pop(allowed_job_name)
            else:
                print("Wrong entry in job file:", allowed_job)
                continue

            found = False
            for job in self.job_loader.jobs:
                if job.filename == allowed_job_name:
                    found = True
                    job.allowed = True
                    if "max" in allowed_job_settings.keys():
                        job.generate_max = int(allowed_job_settings["max"])
                    if "chance" in allowed_job_settings.keys():
                        job.chance = int(allowed_job_settings["chance"])

                    break
            if not found:
                print("Job not found:", allowed_job)
                continue

        self.scheduler = SimpleScheduler(
            self.config_file["default_base_model"], self.config_file["default_refiner"]
        )

        if "generations_per_full_run" in self.config_file.keys():
            self.scheduler.generations_per_full_run = self.config_file[
                "generations_per_full_run"
            ]
        if args.g != None:
            self.scheduler.generations_per_full_run = args.g
        print("Generations per full run:", self.scheduler.generations_per_full_run)

        for job in self.job_loader.jobs:
            if job.allowed:
                self.scheduler.add_job(job)

        self.scheduler.calculate_and_set_generations_per_group()

        print("Job Groups:")
        for group in self.scheduler.job_groups:
            print("  ", group, ", jobs_per_run:", group.jobs_per_run)
            if verbose:
                for job in group.jobs:
                    print("      " + job.filename)

        imageHandler = ImageHandler()

        imageHandler.load_images([job_file_dir])

        if verbose:
            print("Input images:")
            for image in imageHandler.images.values():
                print("  " + str(image))

        prompt_expander = PromptExpander()

        prompt_expander.load_expander_prompts([job_file_dir])

        print("Prompt expander rules:", len(prompt_expander.expansions_rules))
        if verbose:
            for key in prompt_expander.expansions_rules.keys():
                print(
                    "  " + key + " -> " + prompt_expander.expansions_rules[key].filename
                )

        print("Number of pictures per jobfile:", number_of_pictures)

        if just_analyse_models:
            sys.exit(0)

        self.fooocus_server = FooocusServer()
        self.fooocus_server.output_base_dir = self.config_file["fooocus_output_dir"]
        self.fooocus_server.run()
        connected = self.fooocus_server.connect_to_fooocus()
        if not connected:
            sys.exit(0)

        self.fooocus_server.wait_for_cooldown = silent

        diag = Dialog_xy()

        while True:

            if self.fooocus_server.prompt_queue.qsize() < 10:

                job: Job = self.scheduler.get_next_job()

                # TODO: all "continues" here are a blocker if the current group has no suitable jobs left
                if job_list_file != None and job.filename not in job_filenames:
                    continue

                if job.chance > 0:
                    if random.randint(0, 100) > job.chance:
                        continue
                if job.generate_max > -1:
                    if job.generate_max == 0:
                        continue
                    else:
                        job.generate_max -= 1

                # load prompt values
                prompt = Prompt()
                prompt.parent_job = job
                if output_format != None:
                    prompt.output_format = output_format

                expanded_prompt = prompt_expander.expand_prompt(job.raw_prompt)
                prompt.prompt = job.raw_prompt_to_str(expanded_prompt)
                prompt.number_of_pictures = number_of_pictures
                prompt.negative_prompt = job.raw_prompt_to_str(job.raw_negative_prompt)
                prompt.base_model = self.scheduler.get_current_job_group().model
                prompt.refiner_model = (
                    self.scheduler.get_current_job_group().refiner_model
                )
                if prompt.refiner_model == "":
                    prompt.refiner_model = "None"
                refiner_switch_at = job.get_refiner_switch_for_model(
                    prompt.base_model, prompt.refiner_model
                )
                if refiner_switch_at != None:
                    prompt.refiner_switch_at = refiner_switch_at
                quality = job.get_performance_for_model(
                    prompt.base_model, prompt.refiner_model
                )
                if quality != None:
                    prompt.quality = quality
                guidance = job.get_guidance_for_model(
                    prompt.base_model, prompt.refiner_model
                )
                if guidance != None:
                    prompt.guidance = guidance

                if job.is_preset_key_present("aspect_ratios"):
                    size = random.choice(job.get_preset("aspect_ratios"))
                    prompt.size = FooocusGradioConstants.SIZES[size]
                else:
                    size_found = False
                    while not size_found:
                        size = random.choice(list(FooocusGradioConstants.SIZES.keys()))
                        propability_of_size = (
                            FooocusGradioConstants.SIZES_PROBABILITIES[size]
                        )
                        if random.randint(1, 100) < propability_of_size:
                            prompt.size = FooocusGradioConstants.SIZES[size]
                            size_found = True

                if job.is_preset_key_present("faceswap"):
                    prompt.input_image = True
                    prompt.input_image_mode_parameter212 = "ip"
                    faces_definitions = job.get_preset("faceswap")
                    if len(faces_definitions) >= 1 and imageHandler.is_image_present(
                        faces_definitions[0]["image"]
                    ):
                        prompt.image_prompt_1_image = imageHandler.get_image_as_base64(
                            faces_definitions[0]["image"]
                        )
                        prompt.image_prompt_1_stopAt = faces_definitions[0]["stop_at"]
                        prompt.image_prompt_1_weight = faces_definitions[0]["weight"]
                        prompt.image_prompt_1_type = (
                            FooocusGradioConstants.IMAGE_PROMPT_TYPE_FACESWAP
                        )
                    if len(faces_definitions) >= 2 and imageHandler.is_image_present(
                        faces_definitions[1]["image"]
                    ):
                        prompt.image_prompt_2_image = imageHandler.get_image_as_base64(
                            faces_definitions[1]["image"]
                        )
                        prompt.image_prompt_2_stopAt = faces_definitions[1]["stop_at"]
                        prompt.image_prompt_2_weight = faces_definitions[1]["weight"]
                        prompt.image_prompt_2_type = (
                            FooocusGradioConstants.IMAGE_PROMPT_TYPE_FACESWAP
                        )
                    if len(faces_definitions) >= 3 and imageHandler.is_image_present(
                        faces_definitions[2]["image"]
                    ):
                        prompt.image_prompt_3_image = imageHandler.get_image_as_base64(
                            faces_definitions[2]["image"]
                        )
                        prompt.image_prompt_3_stopAt = faces_definitions[2]["stop_at"]
                        prompt.image_prompt_3_weight = faces_definitions[2]["weight"]
                        prompt.image_prompt_3_type = (
                            FooocusGradioConstants.IMAGE_PROMPT_TYPE_FACESWAP
                        )
                    if len(faces_definitions) >= 4 and imageHandler.is_image_present(
                        faces_definitions[3]["image"]
                    ):
                        prompt.image_prompt_4_image = imageHandler.get_image_as_base64(
                            faces_definitions[3]["image"]
                        )
                        prompt.image_prompt_4_stopAt = faces_definitions[3]["stop_at"]
                        prompt.image_prompt_4_weight = faces_definitions[3]["weight"]
                        prompt.image_prompt_4_type = (
                            FooocusGradioConstants.IMAGE_PROMPT_TYPE_FACESWAP
                        )

                if job.is_preset_key_present("styles"):
                    prompt.styles = job.get_preset("styles")

                if job.is_preset_key_present("seed"):
                    prompt.seed = job.get_preset("seed")

                self.fooocus_server.add_prompt(prompt)

                self.scheduler.register_next_generated_image_in_group()
                self.scheduler.check_and_switch_group()
            else:
                sleep(0.3)

            if diag.result != None:
                break

        print(
            "Stopping fooocus_server, waiting for current generation and hardlinking to be finished..."
        )
        self.fooocus_server.stop()
        while self.fooocus_server.fooocus_server_loop_running:
            sleep(0.06)

        end_time = timer()
        print("runtime:", timedelta(seconds=end_time - start_time))
        print("generated images:", self.fooocus_server.number_of_generated_images)
        print("all done, exit")


if __name__ == "__main__":
    fr = FooocusRunner()
    fr.main()


def main():
    fr = FooocusRunner()
    fr.main()
