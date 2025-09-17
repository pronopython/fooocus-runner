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

import base64


class Image:

    def __init__(self):
        self.image_filename = ""
        self.image_full_filename = ""
        self.base64string = ""

    def load_from_imagefile(self, image_filename, image_full_filename):
        self.image_full_filename = image_full_filename
        self.image_filename = image_filename

        raw_base64_string = self.get_image_as_base64_string(self.image_full_filename)
        if raw_base64_string != "":
            media_type = self.get_media_type_string(self.image_filename)
            self.base64string = media_type + raw_base64_string
            return True
        else:
            return False

    def get_image_as_base64_string(self, filename):
        with open(filename, "rb") as image_file:
            byte_encoded = base64.b64encode(image_file.read())
            string_encoded = byte_encoded.decode("utf-8")
            return string_encoded
        return ""

    def get_media_type_string(self, filename: str):
        if filename.lower().endswith(".png"):
            return "data:image/png;base64,"
        else:
            return "data:image/jpeg;base64,"

    def __str__(self):
        out = self.image_filename + " (base64:" + str(len(self.base64string)) + "bytes)"
        return out
