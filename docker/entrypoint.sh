#!/usr/bin/env bash

# BSD 3-Clause License
#
# Copyright (c) 2025, Ekumen Inc.
# All rights reserved.
#
# Redistribution and use in source and binary forms, with or without
# modification, are permitted provided that the following conditions are met:
#
# 1. Redistributions of source code must retain the above copyright notice, this
#    list of conditions and the following disclaimer.
#
# 2. Redistributions in binary form must reproduce the above copyright notice,
#    this list of conditions and the following disclaimer in the documentation
#    and/or other materials provided with the distribution.
#
# 3. Neither the name of the copyright holder nor the names of its
#    contributors may be used to endorse or promote products derived from
#    this software without specific prior written permission.
#
# THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
# AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
# IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
# DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE
# FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL
# DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR
# SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER
# CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY,
# OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
# OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.

sudo chown ubuntu /isaac-sim/kit/cache -R
sudo chown ubuntu /isaac-sim/kit/data -R
sudo chown ubuntu /isaac-sim/kit/logs -R

MODE=""
if [ "$HEADLESS" == "true" ]; then
    MODE="--headless"
fi

KEEPALIVE_ARG=""
if [ "$KEEPALIVE" == "true" ]; then
    KEEPALIVE_ARG="--keepalive"
fi

COSMOS_ARG=""
if [ "$COSMOS" == "true" ]; then
    COSMOS_ARG="--cosmos"
fi

/isaac-sim/python.sh /home/ubuntu/ws/icar_sim_sdg/entrypoint.py --count ${COUNT} $MODE $KEEPALIVE_ARG $COSMOS_ARG
