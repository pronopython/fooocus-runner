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


from setuptools import setup

setup(
    name="Fooocus-Runner",
    version="1.0.0",
    description="automate and batch process the AI tool Fooocus",
    url="https://github.com/pronopython/fooocus-runner",
    author="pronopython",
    author_email="pronopython@proton.me",
    license="GNU GENERAL PUBLIC LICENSE V3",
    packages=[
        "fooocusrunner",
        "fooocusrunner.fooocus_adapter",
        "fooocusrunner.input_images",
        "fooocusrunner.jobs",
        "fooocusrunner.prompt_expander",
        "fooocusrunner.scheduler",
    ],
    install_requires=["setuptools", "gradio_client==0.5.0", "slugify"],
    entry_points={
        "console_scripts": ["fooocusrunner=fooocusrunner.fooocus_runner:main"]
    },
)
