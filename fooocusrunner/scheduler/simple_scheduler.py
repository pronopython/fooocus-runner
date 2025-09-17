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

import math
import random

from fooocusrunner.scheduler.job_group import JobGroup


class SimpleScheduler:

    GENERATIONS_PER_FULL_RUN = 120 * 6  # 120, 120*20
    GENERATIONS_PER_MODEL_MINIMUM = 3

    def __init__(self, default_model, default_refiner_model):
        self.factor = 1
        self.all_jobs = []
        self.job_groups = []
        self.current_group_pos = 0
        self.generated_in_current_group = 0
        self.generations_per_full_run = self.GENERATIONS_PER_FULL_RUN

        self.default_model = default_model
        self.default_refiner_model = default_refiner_model
        self.default_group = None

    def add_job(self, job):
        self.all_jobs.append(job)

        # TODO currently only divided by models only; need faces + loras also!
        if job.is_preset_key_present("models"):
            for model in job.get_preset("models"):
                found_group = False
                for group in self.job_groups:
                    job_refiner_model = ""
                    if "refiner_model" in model.keys():
                        job_refiner_model = model["refiner_model"]
                    if (group.model == model["model"]) and (
                        group.refiner_model == job_refiner_model
                    ):
                        group.jobs.append(job)
                        found_group = True
                        break
                if not found_group:
                    new_group = JobGroup()
                    new_group.model = model["model"]
                    if "refiner_model" in model.keys():
                        new_group.refiner_model = model["refiner_model"]
                    else:
                        new_group.refiner_model = ""
                    self.job_groups.append(new_group)
                    new_group.jobs.append(job)
        else:
            # this is used if the job has no model set in its yaml
            # the default group is only created if needed
            if self.default_group == None:
                self.default_group = JobGroup()
                self.default_group.model = self.default_model
                self.default_group.refiner_model = self.default_refiner_model
                self.job_groups.append(self.default_group)
            self.default_group.jobs.append(job)

    def calculate_and_set_generations_per_group(self):
        total_jobs = 0
        for group in self.job_groups:
            total_jobs += len(group.jobs)
        self.factor = self.generations_per_full_run / total_jobs
        print("Total Jobs:", total_jobs)
        print("factor", self.factor)
        for group in self.job_groups:
            group.jobs_per_run = math.ceil(len(group.jobs) * self.factor)
            if group.jobs_per_run < self.GENERATIONS_PER_MODEL_MINIMUM:
                group.jobs_per_run = self.GENERATIONS_PER_MODEL_MINIMUM

    def get_next_job(self):
        group = self.job_groups[self.current_group_pos]
        return random.choice(group.jobs)

    def register_next_generated_image_in_group(self):
        self.generated_in_current_group += 1

    def check_and_switch_group(self):
        if (
            self.generated_in_current_group
            >= self.job_groups[self.current_group_pos].jobs_per_run
        ):
            self.generated_in_current_group = 0
            self.current_group_pos += 1
            if self.current_group_pos >= len(self.job_groups):
                self.current_group_pos = 0

    def get_current_job_group(self):
        return self.job_groups[self.current_group_pos]
