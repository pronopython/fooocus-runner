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

class FooocusGradioConstants:

    SIZES = {
        "1:2": '704×1408 <span style="color: grey;"> ∣ 1:2</span>',
        "11:21": '704×1344 <span style="color: grey;"> ∣ 11:21</span>',
        "4:7": '768×1344 <span style="color: grey;"> ∣ 4:7</span>',
        "3:5": '768×1280 <span style="color: grey;"> ∣ 3:5</span>',
        "13:19": '832×1216 <span style="color: grey;"> ∣ 13:19</span>',  # ~2:3
        "13:18": '832×1152 <span style="color: grey;"> ∣ 13:18</span>',
        "7:9": '896×1152 <span style="color: grey;"> ∣ 7:9</span>',
        "14:17": '896×1088 <span style="color: grey;"> ∣ 14:17</span>',
        "15:17": '960×1088 <span style="color: grey;"> ∣ 15:17</span>',
        "15:16": '960×1024 <span style="color: grey;"> ∣ 15:16</span>',
        "1:1": '1024×1024 <span style="color: grey;"> ∣ 1:1</span>',  # 1:1
        "16:15": '1024×960 <span style="color: grey;"> ∣ 16:15</span>',
        "17:15": '1088×960 <span style="color: grey;"> ∣ 17:15</span>',
        "17:14": '1088×896 <span style="color: grey;"> ∣ 17:14</span>',
        "9:7": '1152×896 <span style="color: grey;"> ∣ 9:7</span>',
        "18:13": '1152×832 <span style="color: grey;"> ∣ 18:13</span>',
        "19:13": '1216×832 <span style="color: grey;"> ∣ 19:13</span>',  # ~3:2
        "5:3": '1280×768 <span style="color: grey;"> ∣ 5:3</span>',
        "7:4": '1344×768 <span style="color: grey;"> ∣ 7:4</span>',
        "21:11": '1344×704 <span style="color: grey;"> ∣ 21:11</span>',
        "2:1": '1408×704 <span style="color: grey;"> ∣ 2:1</span>',
        "23:11": '1472×704 <span style="color: grey;"> ∣ 23:11</span>',
        "12:5": '1536×640 <span style="color: grey;"> ∣ 12:5</span>',
        "5:2": '1600×640 <span style="color: grey;"> ∣ 5:2</span>',
        "26:9": '1664×576 <span style="color: grey;"> ∣ 26:9</span>',
        "3:1": '1728×576 <span style="color: grey;"> ∣ 3:1</span>',
    }

    IMAGE_PROMPT_TYPE_IMAGEPROMPT = "ImagePrompt"
    IMAGE_PROMPT_TYPE_FACESWAP = "FaceSwap"
    SIZES_PROBABILITIES = {
        "1:2": 0,
        "11:21": 0,
        "4:7": 0,
        "3:5": 0,
        "13:19": 100,  # ~2:3
        "13:18": 0,
        "7:9": 0,
        "14:17": 0,
        "15:17": 0,
        "15:16": 0,
        "1:1": 10,  # 1:1
        "16:15": 0,
        "17:15": 0,
        "17:14": 0,
        "9:7": 0,
        "18:13": 0,
        "19:13": 30,  # ~3:2
        "5:3": 0,
        "7:4": 0,
        "21:11": 0,
        "2:1": 0,
        "23:11": 0,
        "12:5": 0,
        "5:2": 0,
        "26:9": 0,
        "3:1": 0,
    }
    SIZES_PROBABILITIES_OLD = {
        "1:2": 30,
        "11:21": 30,
        "4:7": 40,
        "3:5": 40,
        "13:19": 100,  # ~2:3
        "13:18": 50,
        "7:9": 50,
        "14:17": 50,
        "15:17": 50,
        "15:16": 50,
        "1:1": 100,  # 1:1
        "16:15": 50,
        "17:15": 50,
        "17:14": 50,
        "9:7": 50,
        "18:13": 50,
        "19:13": 100,  # ~3:2
        "5:3": 40,
        "7:4": 20,
        "21:11": 20,
        "2:1": 10,
        "23:11": 10,
        "12:5": 10,
        "5:2": 10,
        "26:9": 10,
        "3:1": 5,
    }
