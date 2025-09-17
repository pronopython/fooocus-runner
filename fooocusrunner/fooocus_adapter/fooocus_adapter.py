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

from gradio_client import Client

from fooocusrunner.fooocus_adapter.prompt import Prompt


class FooocusAdapter:

    def __init__(self):
        self.client = None
        self.connected = False

    def connect_client(self):
        self.client = Client("http://localhost:7865", serialize=False)
        # TODO: The `serialize` parameter is deprecated and will be removed. Please use the equivalent `upload_files`
        # parameter instead.
        self.connected = True

    def setup_generation_parameters(self, prompt: Prompt):
        result = self.client.predict(
            # gradio_job = self.client.submit(   #noqa E800
            False,  # bool in 'Generate Image Grid for Each Batch' Checkbox component
            prompt.prompt,  # str in 'parameter_12' Textbox component
            # str in 'Negative Prompt' Textbox component
            prompt.negative_prompt,
            prompt.styles,  # List[str] in 'Selected Styles' Checkboxgroup component
            prompt.quality,  # str in 'Performance' Radio component
            # '704×1408 <span style="color: grey;"> ∣ 1:2</span>',  # str in 'Aspect Ratios' Radio component #noqa E800
            prompt.size,  # str in 'Aspect Ratios' Radio component
            # int | float (numeric value between 1 and 100) number of images in 'Image Number' Slider component
            prompt.number_of_pictures,
            prompt.output_format,  # str in 'Output Format' Radio component
            str(prompt.seed),  # str in 'Seed' Textbox component
            False,  # bool in 'Read wildcards in order' Checkbox component
            # int | float (numeric value between 0.0 and 30.0) in 'Image Sharpness' Slider component
            2,
            # int | float (numeric value between 1.0 and 30.0) in 'Guidance Scale' Slider component
            prompt.guidance,
            prompt.base_model,  # str (Option from: []) in 'Base Model (SDXL only)' Dropdown component
            prompt.refiner_model,  # str (Option from: ['None', ]) in 'Refiner (SDXL or SD 1.5)' Dropdown component
            # int | float (numeric value between 0.1 and 1.0) in 'Refiner Switch At' Slider component
            prompt.refiner_switch_at,
            # Loras
            False,  # bool in 'Enable' Checkbox component
            "None",  # str (Option from: ['None', ])in 'LoRA 1' Dropdown component
            # int | float (numeric value between -2 and 2)in 'Weight' Slider component
            -2,
            False,  # bool in 'Enable' Checkbox component
            "None",  # str (Option from: ['None', ])in 'LoRA 2' Dropdown component
            # int | float (numeric value between -2 and 2)in 'Weight' Slider component
            -2,
            False,  # bool in 'Enable' Checkbox component
            "None",  # str (Option from: ['None', ])in 'LoRA 3' Dropdown component
            # int | float (numeric value between -2 and 2)in 'Weight' Slider component
            -2,
            False,  # bool in 'Enable' Checkbox component
            "None",  # str (Option from: ['None', ])in 'LoRA 4' Dropdown component
            # int | float (numeric value between -2 and 2)in 'Weight' Slider component
            -2,
            False,  # bool in 'Enable' Checkbox component
            "None",  # str (Option from: ['None', ])in 'LoRA 5' Dropdown component
            # int | float (numeric value between -2 and 2)	in 'Weight' Slider component
            -2,
            #########
            prompt.input_image,  # bool in 'Input Image' Checkbox component
            # ""    default
            # "ip"  for "image prompt"
            # uov   used for ???
            prompt.input_image_mode_parameter212,  # str in 'parameter_212' Textbox component
            # "uov",  # str in 'parameter_212' Textbox component
            "Disabled",  # str in 'Upscale or Variation:' Radio component
            # str (filepath or URL to image) in 'Image' Image component
            # self.MIN_PNG,
            None,
            ["Left"],  # List[str] in 'Outpaint Direction' Checkboxgroup component
            # str (filepath or URL to image)in 'Image' Image component
            # self.MIN_PNG,
            None,
            "",  # str in 'Inpaint Additional Prompt' Textbox component
            # str (filepath or URL to image) in 'Mask Upload' Image component
            # self.MIN_PNG,
            None,
            # advanced
            True,  # bool in 'Disable Preview' Checkbox component
            True,  # bool in 'Disable Intermediate Results' Checkbox component
            False,  # bool in 'Disable seed increment' Checkbox component
            False,  # bool in 'Black Out NSFW' Checkbox component
            # int | float (numeric value between 0.1 and 3.0) in 'Positive ADM Guidance Scaler' Slider component
            1.5,
            # int | float (numeric value between 0.1 and 3.0) in 'Negative ADM Guidance Scaler' Slider component
            0.8,
            # int | float (numeric value between 0.0 and 1.0)in 'ADM Guidance End At Step' Slider component
            0.3,
            # int | float (numeric value between 1.0 and 30.0) in 'CFG Mimicking from TSNR' Slider component
            7,
            # int | float (numeric value between 1 and 12) in 'CLIP Skip' Slider component
            2,
            # str (Option from: ['euler', 'euler_ancestral', 'heun', 'heunpp2', 'dpm_2', 'dpm_2_ancestral', 'lms', 'dpm_fast', 'dpm_adaptive', 'dpmpp_2s_ancestral', 'dpmpp_sde', 'dpmpp_sde_gpu', 'dpmpp_2m', 'dpmpp_2m_sde', 'dpmpp_2m_sde_gpu', 'dpmpp_3m_sde', 'dpmpp_3m_sde_gpu', 'ddpm', 'lcm', 'tcd', 'restart', 'ddim', 'uni_pc', 'uni_pc_bh2']) in 'Sampler' Dropdown component # noqa E501
            "dpmpp_2m_sde_gpu",
            # str (Option from: ['normal', 'karras', 'exponential', 'sgm_uniform', 'simple', 'ddim_uniform', 'lcm', 'turbo', 'align_your_steps', 'tcd', 'edm_playground_v2.5']) in 'Scheduler' Dropdown component # noqa E501
            "karras",
            # str (Option from: ['Default (model)']) in 'VAE' Dropdown component
            "Default (model)",
            # int | float (numeric value between -1 and 200) in 'Forced Overwrite of Sampling Step' Slider component
            -1,
            # int | float (numeric value between -1 and 200) in 'Forced Overwrite of Refiner Switch Step' Slider component # noqa E501
            -1,
            # int | float (numeric value between -1 and 2048) in 'Forced Overwrite of Generating Width' Slider component # noqa E501
            -1,
            # int | float (numeric value between -1 and 2048) in 'Forced Overwrite of Generating Height' Slider component # noqa E501
            -1,
            # int | float (numeric value between -1 and 1.0) in 'Forced Overwrite of Denoising Strength of "Vary"' Slider component # noqa E501
            -1,
            # int | float (numeric value between -1 and 1.0) in 'Forced Overwrite of Denoising Strength of "Upscale"' Slider component # noqa E501
            -1,
            False,  # bool in 'Mixing Image Prompt and Vary/Upscale' Checkbox component
            False,  # bool in 'Mixing Image Prompt and Inpaint' Checkbox component
            False,  # bool in 'Debug Preprocessors' Checkbox component
            False,  # bool in 'Skip Preprocessors' Checkbox component
            # int | float (numeric value between 1 and 255) in 'Canny Low Threshold' Slider component
            64,
            # int | float (numeric value between 1 and 255) in 'Canny High Threshold' Slider component
            128,
            # str (Option from: ['joint', 'separate', 'vae']) in 'Refiner swap method' Dropdown component
            "joint",
            # int | float (numeric value between 0.0 and 1.0) in 'Softness of ControlNet' Slider component
            0.25,
            False,  # bool in 'Enabled' Checkbox component ## ----> "freeU"
            # int | float (numeric value between 0 and 2) in 'B1' Slider component
            1.01,
            # int | float (numeric value between 0 and 2) in 'B2' Slider component
            1.02,
            # int | float (numeric value between 0 and 4) in 'S1' Slider component
            0.99,
            # int | float (numeric value between 0 and 4) in 'S2' Slider component
            0.95,
            False,  # bool in 'Debug Inpaint Preprocessing' Checkbox component
            False,  # bool in 'Disable initial latent in inpaint' Checkbox component
            # str (Option from: ['None', 'v1', 'v2.5', 'v2.6']) in 'Inpaint Engine' Dropdown component
            "v2.6",
            # int | float (numeric value between 0.0 and 1.0) in 'Inpaint Denoising Strength' Slider component
            1.0,
            # int | float (numeric value between 0.0 and 1.0) in 'Inpaint Respective Field' Slider component
            0.618,
            False,  # bool in 'Enable Advanced Masking Features' Checkbox component
            False,  # bool in 'Invert Mask When Generating' Checkbox component
            # int | float (numeric value between -64 and 64) in 'Mask Erode or Dilate' Slider component
            0,
            False,  # bool in 'Save only final enhanced image' Checkbox component
            False,  # bool in 'Save Metadata to Images' Checkbox component
            "fooocus",  # str in 'Metadata Scheme' Radio component
            #
            # image prompts
            # str (filepath or URL to image) in 'Image' Image component
            # self.MIN_PNG,
            prompt.image_prompt_1_image,
            # int | float (numeric value between 0.0 and 1.0) in 'Stop At' Slider component
            prompt.image_prompt_1_stopAt,
            # int | float (numeric value between 0.0 and 2.0) in 'Weight' Slider component
            prompt.image_prompt_1_weight,
            # "ImagePrompt",  # str in 'Type' Radio component
            prompt.image_prompt_1_type,
            # str (filepath or URL to image) in 'Image' Image component
            prompt.image_prompt_2_image,
            # int | float (numeric value between 0.0 and 1.0) in 'Stop At' Slider component
            prompt.image_prompt_2_stopAt,
            # int | float (numeric value between 0.0 and 2.0) in 'Weight' Slider component
            prompt.image_prompt_2_weight,
            prompt.image_prompt_2_type,  # str in 'Type' Radio component
            # str (filepath or URL to image) in 'Image' Image component
            prompt.image_prompt_3_image,
            # int | float (numeric value between 0.0 and 1.0) in 'Stop At' Slider component
            prompt.image_prompt_3_stopAt,
            # int | float (numeric value between 0.0 and 2.0) in 'Weight' Slider component
            prompt.image_prompt_3_weight,
            prompt.image_prompt_3_type,  # str in 'Type' Radio component
            # str (filepath or URL to image) in 'Image' Image component
            prompt.image_prompt_4_image,
            # int | float (numeric value between 0.0 and 1.0) in 'Stop At' Slider component
            prompt.image_prompt_4_stopAt,
            # int | float (numeric value between 0.0 and 2.0) in 'Weight' Slider component
            prompt.image_prompt_4_weight,
            prompt.image_prompt_4_type,  # str in 'Type' Radio component
            False,  # bool in 'Debug GroundingDINO' Checkbox component
            # int | float (numeric value between -64 and 64) in 'GroundingDINO Box Erode or Dilate' Slider component
            0,
            False,  # bool in 'Debug Enhance Masks' Checkbox component
            # enhance
            # str (filepath or URL to image) in 'Use with Enhance, skips image generation' Image component
            # self.MIN_PNG,
            None,
            False,  # bool in 'Enhance' Checkbox component
            "Disabled",  # str in 'Upscale or Variation:' Radio component
            "Before First Enhancement",  # str in 'Order of Processing' Radio component
            "Original Prompts",  # str in 'Prompt' Radio component
            False,  # bool in 'Enable' Checkbox component
            "Howdy!",  # str in 'Detection prompt' Textbox component
            "Howdy!",  # str in 'Enhancement positive prompt' Textbox component
            "Howdy!",  # str in 'Enhancement negative prompt' Textbox component
            # str (Option from: ['u2net', 'u2netp', 'u2net_human_seg', 'u2net_cloth_seg', 'silueta', 'isnet-general-use', 'isnet-anime', 'sam']) in 'Mask generation model' Dropdown component # noqa E501
            "u2net",
            # str (Option from: ['full', 'upper', 'lower']) in 'Cloth category' Dropdown component
            "full",
            # str (Option from: ['vit_b', 'vit_l', 'vit_h']) in 'SAM model' Dropdown component
            "vit_b",
            # int | float (numeric value between 0.0 and 1.0) in 'Text Threshold' Slider component
            0,
            # int | float (numeric value between 0.0 and 1.0) in 'Box Threshold' Slider component
            0,
            # int | float (numeric value between 0 and 10) in 'Maximum number of detections' Slider component
            0,
            True,  # bool in 'Disable initial latent in inpaint' Checkbox component
            # str (Option from: ['None', 'v1', 'v2.5', 'v2.6']) in 'Inpaint Engine' Dropdown component
            "v2.6",
            # int | float (numeric value between 0.0 and 1.0) in 'Inpaint Denoising Strength' Slider component
            1.0,
            # int | float (numeric value between 0.0 and 1.0)in 'Inpaint Respective Field' Slider component
            0.618,
            # int | float (numeric value between -64 and 64) in 'Mask Erode or Dilate' Slider component
            0,
            False,  # bool in 'Invert Mask' Checkbox component
            False,  # bool in 'Enable' Checkbox component
            "",  # str in 'Detection prompt' Textbox component
            "",  # str in 'Enhancement positive prompt' Textbox component
            "",  # str in 'Enhancement negative prompt' Textbox component
            # str (Option from: ['u2net', 'u2netp', 'u2net_human_seg', 'u2net_cloth_seg', 'silueta', 'isnet-general-use', 'isnet-anime', 'sam']) in 'Mask generation model' Dropdown component # noqa E501
            "u2net",
            # str (Option from: ['full', 'upper', 'lower']) in 'Cloth category' Dropdown component
            "full",
            # str (Option from: ['vit_b', 'vit_l', 'vit_h']) in 'SAM model' Dropdown component
            "vit_b",
            # int | float (numeric value between 0.0 and 1.0)in 'Text Threshold' Slider component
            0,
            # int | float (numeric value between 0.0 and 1.0) in 'Box Threshold' Slider component
            0,
            # int | float (numeric value between 0 and 10)in 'Maximum number of detections' Slider component
            0,
            True,  # bool in 'Disable initial latent in inpaint' Checkbox component
            # str (Option from: ['None', 'v1', 'v2.5', 'v2.6'])in 'Inpaint Engine' Dropdown component
            "v2.6",
            # int | float (numeric value between 0.0 and 1.0)in 'Inpaint Denoising Strength' Slider component
            1,
            # int | float (numeric value between 0.0 and 1.0)in 'Inpaint Respective Field' Slider component
            0.618,
            # int | float (numeric value between -64 and 64)in 'Mask Erode or Dilate' Slider component
            0,
            False,  # bool in 'Invert Mask' Checkbox component
            False,  # bool in 'Enable' Checkbox component
            "Howdy!",  # str in 'Detection prompt' Textbox component
            "Howdy!",  # str in 'Enhancement positive prompt' Textbox component
            "Howdy!",  # str in 'Enhancement negative prompt' Textbox component
            # str (Option from: ['u2net', 'u2netp', 'u2net_human_seg', 'u2net_cloth_seg', 'silueta', 'isnet-general-use', 'isnet-anime', 'sam'])in 'Mask generation model' Dropdown component # noqa E501
            "u2net",
            # str (Option from: ['full', 'upper', 'lower'])in 'Cloth category' Dropdown component
            "full",
            # str (Option from: ['vit_b', 'vit_l', 'vit_h'])in 'SAM model' Dropdown component
            "vit_b",
            # int | float (numeric value between 0.0 and 1.0)in 'Text Threshold' Slider component
            0,
            # int | float (numeric value between 0.0 and 1.0)in 'Box Threshold' Slider component
            0,
            # int | float (numeric value between 0 and 10)in 'Maximum number of detections' Slider component
            0,
            False,  # bool in 'Disable initial latent in inpaint' Checkbox component
            # str (Option from: ['None', 'v1', 'v2.5', 'v2.6'])in 'Inpaint Engine' Dropdown component
            "v2.6",
            # int | float (numeric value between 0.0 and 1.0)in 'Inpaint Denoising Strength' Slider component
            1,
            # int | float (numeric value between 0.0 and 1.0)in 'Inpaint Respective Field' Slider component
            0.618,
            # int | float (numeric value between -64 and 64)in 'Mask Erode or Dilate' Slider component
            0,
            False,  # bool in 'Invert Mask' Checkbox component
            fn_index=67,
        )
        return result

    def start_generation(self):
        gradio_job = self.client.submit(fn_index=68)
        return gradio_job

    def stop(self):  # TODO not used?! remove
        result = self.client.predict(fn_index=0)
        return result

    def test_fn(self):  # TODO for testing, remove
        gradio_job = self.client.submit(fn_index=73)
        return gradio_job

    #  no  know comment
    #   0   -
    #   1   -
    #   8   ?   error, missing "data"
    #   13  ?   error, missing "data"
    #   16  ?   error, missing "data"
    #   19  ?   error, missing "data", as job ok but no result
    #   23  -
    #   24      returns: "uov"
    #   25      returns: "inpaint"
    #   26      returns: "ip"
    #   27      returns: "desc"
    #   28      returns: "enhance"
    #   29      returns: "metadata"
    #   34      URL of history log.html
    #   37  -
    #   39  -   in queue as long as generation
    #   46  lots of selection values (loras etc), setup for ui?
    #   49  -   in queue as long as generation
    #   61  ?   send "", results in bool dictionary
    #   65  -  static / dynamic dictionary
    #   67  setup generation
    #   68  start generation
    #   69  ?
    #   70  URL of Log
    #   71  -
    #   72  -
    #   73  dictionary with unknown booleans
