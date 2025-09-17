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


class Job:

    PERFORMANCE_QUALITY = "Quality"
    PERFORMANCE_SPEED = "Speed"

    ORIENTATION_MIXED = "mixed"
    ORIENTATION_PORTRAIT = "portrait"
    ORIENTATION_LANDSCAPE = "landscape"

    def __init__(self):

        self.raw_prompt = []
        self.raw_negative_prompt = []
        self.yaml_preset_data = None
        self.full_path_and_filename = ""
        self.filename = ""
        self.prompts = []
        self.name = ""
        self.allowed = False
        self.generate_max = -1
        self.chance = -1
        self.models = []

    def load_from_yaml(self, filename) -> bool:
        self.full_path_and_filename = filename
        self.filename = os.path.basename(filename)
        self.name = Path(self.full_path_and_filename).stem
        blocks = [[]]
        current_block = 0
        with open(filename, "r", encoding="utf-8") as file_in:
            for line in file_in:
                line = line.rstrip()
                if len(line) == 0 or line.startswith("#"):
                    continue
                if line.startswith("---"):
                    current_block += 1
                    blocks.append([])
                else:
                    blocks[current_block].append(line.split("#")[0])
        yaml_data = None

        yaml_str = self.raw_prompt_to_str(blocks[-1])

        yaml_data = yaml.safe_load(yaml_str)

        if len(blocks) == 1:
            if isinstance(yaml_data, str):
                self.raw_prompt = blocks[0]
            else:
                self.yaml_preset_data = yaml_data
        elif len(blocks) == 2:
            self.raw_prompt = blocks[0]
            if isinstance(yaml_data, str):
                self.raw_negative_prompt = blocks[1]
            else:
                self.yaml_preset_data = yaml_data
        elif len(blocks) == 3:
            self.raw_prompt = blocks[0]
            self.raw_negative_prompt = blocks[1]
            self.yaml_preset_data = yaml_data
        else:
            return False

        if len(self.raw_prompt) == 0:
            return False

        return True

    def is_preset_key_present(self, key):
        return self.yaml_preset_data != None and (key in self.yaml_preset_data.keys())

    def get_preset(self, key):
        if self.is_preset_key_present(key):
            return self.yaml_preset_data[key]
        else:
            return None

    def raw_prompt_to_str(self, raw_prompt):
        out = ""
        for line in raw_prompt:
            out = out + line + "\n"
        return out

    def get_refiner_switch_for_model(self, base_model, refiner_model):
        if self.is_preset_key_present("models"):
            for model in self.get_preset("models"):
                if (base_model == model["model"]) and (
                    (
                        ("refiner_model" in model.keys())
                        and (refiner_model == model["refiner_model"])
                    )
                    or refiner_model == ""
                ):
                    # reminder: it does not work to define same model combination twice
                    # or more with different switch_at values
                    if "refiner_switch_at" in model.keys():
                        return model["refiner_switch_at"]
                    else:
                        return None
        return None

    def get_performance_for_model(self, base_model, refiner_model):
        if self.is_preset_key_present("models"):
            for model in self.get_preset("models"):
                if (base_model == model["model"]) and (
                    (
                        ("refiner_model" in model.keys())
                        and (refiner_model == model["refiner_model"])
                    )
                    or refiner_model == ""
                ):
                    # reminder: it does not work to define same model combination twice
                    # or more with different quality values
                    if "performance" in model.keys():
                        return model["performance"]
                    else:
                        return None
        return None

    def get_guidance_for_model(self, base_model, refiner_model):
        if self.is_preset_key_present("models"):
            for model in self.get_preset("models"):
                if (base_model == model["model"]) and (
                    (
                        ("refiner_model" in model.keys())
                        and (refiner_model == model["refiner_model"])
                    )
                    or refiner_model == ""
                ):
                    # reminder: it does not work to define same model combination twice
                    # or more with different quality values
                    if "guidance" in model.keys():
                        return model["guidance"]
                    else:
                        return None
        return None

    def __str__(self):
        out = "Raw Prompt:\n"
        if self.raw_prompt is not None:
            out = out + self.raw_prompt_to_str(self.raw_prompt)
        out = out + "Raw negative Prompt:\n"
        if self.raw_negative_prompt is not None:
            out = out + self.raw_prompt_to_str(self.raw_negative_prompt)
        out = out + "YAML Preset Data:\n"
        if self.yaml_preset_data is not None:
            out = out + str(self.yaml_preset_data)
        return out

    def generate_next_prompt(self):
        pass
