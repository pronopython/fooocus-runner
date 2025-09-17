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


class GradioJobWrapper:

    def __init__(self, gradio_job):
        self.gradio_job = gradio_job

    def is_finished(self):
        return str(self.gradio_job.status()).find("Status.FINISHED: 'FINISHED'") != -1

    def get_dir_and_filenames(self):
        if len(self.gradio_job.outputs()) > 0:
            dir_and_filenames = []
            try:
                last_output = self.gradio_job.outputs()[-1]
                file_list = last_output[3]["value"]
                for file_entry in file_list:
                    name = file_entry["name"]
                    filename = os.path.basename(name)
                    dir_name = str(filename).split("_")[0]
                    dir_and_filenames.append((dir_name, filename))
                return dir_and_filenames

            except Exception:
                return dir_and_filenames
