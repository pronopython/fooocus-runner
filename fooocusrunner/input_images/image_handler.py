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

from fooocusrunner.input_images.image import Image


class ImageHandler:

    def __init__(self):
        self.image_dirs = []
        self.images = {}

    def load_images(self, image_dirs):
        dir_stack = []
        visited_dirs = []
        excluded_dirs = []
        found_image_files = []
        for dir in image_dirs:
            full_dir = os.path.abspath(dir)
            self.image_dirs.append(full_dir)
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
                        f_name.lower().endswith(".jpg")
                        or f_name.lower().endswith(".jpeg")
                        or f_name.lower().endswith(".png")
                    ) and not f_name.startswith("x_"):
                        full_f_name = os.path.join(root, f_name)
                        found_image_files.append((f_name, full_f_name))
        new_images = {}
        for image_filename, image_full_filename in found_image_files:
            image = Image()
            success = image.load_from_imagefile(image_filename, image_full_filename)
            if success:
                new_images[image_filename] = image
        print("Input images loaded:", len(new_images))
        self.images = self.images | new_images

    def get_image_as_base64(self, image_filename):
        if image_filename in self.images.keys():
            return self.images[image_filename].base64string
        else:
            return ""

    def is_image_present(self, image_filename):
        return image_filename in self.images.keys()
