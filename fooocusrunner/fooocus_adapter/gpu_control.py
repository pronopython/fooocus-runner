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

import subprocess


class GpuControl:

    def __init__(self):
        pass

    def get_current_temperature(self):
        p = subprocess.run(
            ["nvidia-smi", "-q", "-d", "TEMPERATURE"], capture_output=True
        )
        text = str(
            p.stdout.decode("utf-8"),
        )
        for line in text.splitlines():
            if line.find("GPU Current Temp") > -1:
                temp_str = int(line.split(":")[1].split("C")[0])
                return temp_str
        return None
