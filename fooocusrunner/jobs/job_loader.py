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
import sys

from fooocusrunner.jobs.job import Job


class JobLoader:

    def __init__(self):
        self.job_dirs = []
        self.jobs = []

    def load_jobs(self, job_dirs):
        dir_stack = []
        visited_dirs = []
        excluded_dirs = []
        found_job_files = []
        for dir in job_dirs:
            full_dir = os.path.abspath(dir)
            self.job_dirs.append(full_dir)
            dir_stack.append(full_dir)
        while len(dir_stack) > 0:
            next_dir = dir_stack.pop()
            for root, d_names, f_names in os.walk(next_dir):
                if root in visited_dirs:
                    continue
                visited_dirs.append(root)
                excluded_dir = False
                for dir in excluded_dirs:
                    if root.startswith(dir):
                        excluded_dir = True
                if excluded_dir:
                    continue
                for d_name in d_names:
                    full_d_name = os.path.join(root, d_name)
                    if d_name.startswith(".") or d_name.startswith("x_"):
                        excluded_dirs.append(full_d_name)
                        continue
                    if full_d_name not in visited_dirs:
                        dir_stack.append(full_d_name)
                for f_name in f_names:
                    if (
                        f_name.endswith(".yaml")
                        and not f_name.startswith("x_")
                        and not f_name.endswith(".joblist.yaml")
                        and not f_name.endswith(".rule.yaml")
                    ):
                        full_f_name = os.path.join(root, f_name)
                        found_job_files.append(full_f_name)
        new_jobs = []
        for job_filename in found_job_files:
            job = Job()
            success = False
            try:
                success = job.load_from_yaml(job_filename)
            except Exception as e:
                print(e)
                print("yaml error in file", job_filename)
                sys.exit(0)
            if success:
                new_jobs.append(job)
            else:
                print(
                    "yaml error in file", job_filename, "(if this is a job)"
                )  # TODO identify job files and filter them early
        print("Jobs created:", len(new_jobs))
        self.jobs.extend(new_jobs)
