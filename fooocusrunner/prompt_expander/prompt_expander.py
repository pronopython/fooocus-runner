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

from fooocusrunner.prompt_expander.prompt_expansion_rule import PromptExpansionRule


class PromptExpander:

    MAX_ROUNDS = 200

    KEYWORDS = ["$br$", "$empty$"]  # TODO "$neg$" to add negative portion

    def __init__(self):
        self.expansions_rules = {}
        self.expander_dirs = []

    def load_expander_prompts(self, expander_dirs):
        dir_stack = []
        visited_dirs = []
        excluded_dirs = []
        found_expander_files = []
        for dir in expander_dirs:
            full_dir = os.path.abspath(dir)
            self.expander_dirs.append(full_dir)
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
                    if f_name.endswith(".rule.yaml") and not f_name.startswith("x_"):
                        full_f_name = os.path.join(root, f_name)
                        found_expander_files.append(full_f_name)
        new_expansions = []
        for expander_filename in found_expander_files:
            expansion = PromptExpansionRule()
            success = False
            try:
                success = expansion.load_from_yaml(expander_filename)
            except Exception as e:
                print(e)
                print("yaml error in file", expander_filename)
                sys.exit(0)
            if success:
                new_expansions.append(expansion)
            else:
                print(
                    "yaml error in file", expander_filename, "(if this is a job)"
                )  # TODO identify job files and filter them early
        for rule in new_expansions:
            self.expansions_rules[rule.id_name] = rule

    def expand_prompt(self, prompt_string_list):
        expanded_prompt = []
        line_queue = []
        for line in prompt_string_list:
            line_queue.append(line)

        while len(line_queue) > 0:
            line: str = line_queue.pop(0)
            start_pos = line.find("$")
            if start_pos > -1:
                end_pos = line.find("$", start_pos + 1)
                if end_pos == -1:
                    return []  # error
                token = line[start_pos : end_pos + 1]
                if token == "$br$":
                    new_lines = line.split("$br$", 1)
                    line_queue.insert(0, new_lines[1])
                    line_queue.insert(0, new_lines[0])
                elif token == "$empty$":
                    new_line = line.replace("$empty$", "", 1)
                    new_line.strip()
                    line_queue.insert(0, new_line)
                else:
                    if token in self.expansions_rules.keys():
                        rule = self.expansions_rules[token]
                        new_line = rule.expand(line)
                        line_queue.insert(0, new_line)
            else:
                expanded_prompt.append(line)

        return expanded_prompt
