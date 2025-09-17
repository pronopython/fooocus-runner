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
import yaml
from pathlib import Path


class ConfigFileHandler:

    def __init__(self):
        pass

    def load_config(self, config_filename):
        config_filename_homedir = str(Path.home()) + "/." + config_filename
        if os.path.exists(config_filename_homedir):
            return self._load_config_from_yaml(config_filename_homedir)
        elif os.path.exists(config_filename):
            return self._load_config_from_yaml(config_filename)
        else:
            return None

    def _load_config_from_yaml(self, config_filename):
        data = None
        with open(config_filename, "r") as stream:
            data = yaml.safe_load(stream)
        return data
