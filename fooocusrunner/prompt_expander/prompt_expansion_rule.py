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
from pathlib import Path
import random


class PromptExpansionRule:

    PROMPT_RULE_PREFIX = "$"

    def __init__(self):
        self.name = ""
        self.id_name = ""
        self.full_path_and_filename = ""
        self.filename = ""
        self.raw_prompt = []

    def load_from_yaml(self, filename) -> bool:
        pass
        self.full_path_and_filename = filename
        self.filename = os.path.basename(filename)
        self.name = Path(self.full_path_and_filename).stem
        self.name = str(self.name).removesuffix(".rule")
        self.id_name = self.PROMPT_RULE_PREFIX + self.name + self.PROMPT_RULE_PREFIX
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

        self.raw_prompt = blocks[0]  # only first block is used
        return True

    def raw_prompt_to_str(self, raw_prompt):
        out = ""
        for line in raw_prompt:
            out = out + line + "\n"
        return out

    def expand(self, prompt: str):
        substituted_line = random.choice(self.raw_prompt)
        new_string = prompt.replace(self.id_name, substituted_line, 1)
        return new_string

    def __str__(self):
        out = "Raw Expansion Rule:\n"
        out = out + "ID: " + self.id_name + "\n"
        out = out + "---"
        if self.raw_prompt is not None:
            out = out + self.raw_prompt_to_str(self.raw_prompt)
        out = out + "---"

        return out
