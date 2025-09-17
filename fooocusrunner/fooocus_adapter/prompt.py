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

import random

from fooocusrunner.fooocus_adapter.fooocus_gradio_constants import (
    FooocusGradioConstants,
)


class Prompt:
    def __init__(
        self,
        parent_job=None,
        refiner_switch_at=0.69,
        prompt="",
        base_model="juggernautXL_v8Rundiffusion.safetensors",
        refiner_model="",
        negative_prompt="",
        quality="Speed",
        seed=-1,
        size=FooocusGradioConstants.SIZES["13:19"],
        number_of_pictures=1,
    ):
        self.refiner_switch_at = refiner_switch_at
        self.base_model = base_model
        self.refiner_model = refiner_model
        self.prompt = prompt
        self.negative_prompt = negative_prompt
        self.quality = quality
        self.size = size
        self.number_of_pictures = number_of_pictures
        self.input_image = False
        self.input_image_mode_parameter212 = (
            ""  # "" (normal) or "ip" (input image) or "uov" (???)
        )
        self.styles = []
        self.guidance = 4
        self.output_format = "jpeg"

        if seed == -1:
            self.seed = random.randrange(0, 9999999999999999999)
        else:
            self.seed = seed

        self.parent_job = parent_job

        self.image_prompt_1_image = None
        self.image_prompt_1_stopAt = 0.5
        self.image_prompt_1_weight = 0.6
        self.image_prompt_1_type = FooocusGradioConstants.IMAGE_PROMPT_TYPE_IMAGEPROMPT

        self.image_prompt_2_image = None
        self.image_prompt_2_stopAt = 0.5
        self.image_prompt_2_weight = 0.6
        self.image_prompt_2_type = FooocusGradioConstants.IMAGE_PROMPT_TYPE_IMAGEPROMPT

        self.image_prompt_3_image = None
        self.image_prompt_3_stopAt = 0.5
        self.image_prompt_3_weight = 0.6
        self.image_prompt_3_type = FooocusGradioConstants.IMAGE_PROMPT_TYPE_IMAGEPROMPT

        self.image_prompt_4_image = None
        self.image_prompt_4_stopAt = 0.5
        self.image_prompt_4_weight = 0.6
        self.image_prompt_4_type = FooocusGradioConstants.IMAGE_PROMPT_TYPE_IMAGEPROMPT

        self.gradio_jobs = []
