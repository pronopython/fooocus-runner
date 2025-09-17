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
import queue
import threading
from time import sleep

import requests

from fooocusrunner.fooocus_adapter.fooocus_adapter import FooocusAdapter
from fooocusrunner.fooocus_adapter.gpu_control import GpuControl
from fooocusrunner.fooocus_adapter.gradio_job_wrapper import GradioJobWrapper
from fooocusrunner.fooocus_adapter.prompt import Prompt


class FooocusServer:

    STATUS_INIT = "init"
    STATUS_IDLE = "idle"
    STATUS_SETTING_UP = "setting up next generation"
    STATUS_GENERATING = "generating"
    STATUS_LINKING_FILES = "linking files"
    STATUS_PAUSED = "paused"
    STATUS_STOPPED = "stopped"
    STATUS_NOT_CONNECTED = "not connected"

    def __init__(self):
        self.fooocus_server_loop_thread = None
        self.fooocus_server_loop_running = False
        self.fooocus_generator_loop_thread = None
        self.fooocus_generator_loop_running = False
        self.fooocus_adapter = FooocusAdapter()
        self.generator_job = None
        self.setter_gradio_job = None
        self.current_generator_gradio_job: GradioJobWrapper = None
        self.current_prompt: Prompt = None
        self.running = False
        self.pause = False
        self.status = self.STATUS_INIT
        self.prompt_queue = queue.Queue()  # Thread Safe!
        self.finished_results = queue.Queue()  # Thread Safe!
        self.output_base_dir = None
        self.wait_for_cooldown = False
        self.cooldown_threshold = 45  # degree celsius
        self.gpu_control = GpuControl()
        self.number_of_generated_images = 0

    def run(self):
        self.running = True
        self.fooocus_generator_loop_thread = threading.Thread(
            target=self.fooocus_generator_loop, args=()
        )
        self.fooocus_generator_loop_thread.daemon = True
        self.fooocus_generator_loop_thread.start()

        self.fooocus_server_loop_thread = threading.Thread(
            target=self.fooocus_server_loop, args=()
        )
        self.fooocus_server_loop_thread.daemon = True
        self.fooocus_server_loop_thread.start()

    def connect_to_fooocus(self):
        try:
            self.fooocus_adapter.connect_client()
        except requests.exceptions.ConnectionError:
            print("Error: Cannot connect to Fooocus. Is Fooocus running?")
            return False
        return True

    def stop(self):
        self.running = False
        while self.fooocus_generator_loop_running:
            sleep(0.06)
        while self.fooocus_server_loop_running:
            sleep(0.06)

    def add_prompt(self, prompt):
        self.prompt_queue.put(prompt)

    def fooocus_server_loop(self):
        self.fooocus_server_loop_running = True

        server_loop_running = True

        while server_loop_running:

            sleep(0.06)

            if not self.fooocus_adapter.connected:
                self.status = self.STATUS_NOT_CONNECTED
                continue

            if (
                self.current_generator_gradio_job != None
                and self.current_generator_gradio_job.is_finished()
            ):
                self.status = self.STATUS_LINKING_FILES

                dir_and_filenames = (
                    self.current_generator_gradio_job.get_dir_and_filenames()
                )
                print("generated:")
                for output_dirname, filename in dir_and_filenames:
                    print(filename)
                    link_source_file = os.path.join(
                        self.output_base_dir, output_dirname, filename
                    )
                    link_destination_path = os.path.join(
                        self.output_base_dir,
                        output_dirname,
                        self.current_prompt.parent_job.name,
                    )
                    link_destination_file = os.path.join(
                        link_destination_path, filename
                    )
                    try:
                        os.makedirs(link_destination_path)
                    except FileExistsError:
                        pass
                    os.link(link_source_file, link_destination_file)
                    self.number_of_generated_images += 1

                self.current_generator_gradio_job = None
                self.status = self.STATUS_IDLE

            if self.running == False and self.current_generator_gradio_job == None:
                server_loop_running = False
                break

            if (
                not self.prompt_queue.empty()
                and self.current_generator_gradio_job == None
            ):

                if self.wait_for_cooldown:
                    current_temperatur = self.gpu_control.get_current_temperature()
                    if current_temperatur > self.cooldown_threshold:
                        print(
                            "current temperatur:",
                            current_temperatur,
                            " (> ",
                            self.cooldown_threshold,
                            ")",
                        )
                        sleep(3)
                        continue

                self.status = self.STATUS_SETTING_UP
                self.current_prompt = self.prompt_queue.get()

                self.fooocus_adapter.setup_generation_parameters(self.current_prompt)

                self.status = self.STATUS_GENERATING
                print("==================")
                print("Generating:", self.current_prompt.parent_job.name)
                print("Base Model: ", self.current_prompt.base_model)
                print("Refiner Model: ", self.current_prompt.refiner_model)
                if self.current_prompt.input_image:
                    print("Using input image / faceswap")
                print("\x1b[3m")
                print(self.current_prompt.prompt + "\x1b[0m")

                gradio_job = self.fooocus_adapter.start_generation()
                self.current_generator_gradio_job = GradioJobWrapper(gradio_job)
                self.current_prompt.gradio_jobs.append(
                    self.current_generator_gradio_job
                )

            self.status = self.STATUS_IDLE

        self.fooocus_server_loop_running = False
        print("Fooocus Server stopped")

    def fooocus_generator_loop(self):
        self.fooocus_generator_loop_running = True
        while self.running:
            if self.generator_job == None:
                sleep(0.10)
                continue
            if not self.fooocus_adapter.connected:
                sleep(0.3)
                continue

        self.fooocus_generator_loop_running = False
