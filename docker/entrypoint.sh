#!/usr/bin/env bash

sudo chown ubuntu /isaac-sim/kit/cache -R
sudo chown ubuntu /isaac-sim/kit/data -R
sudo chown ubuntu /isaac-sim/kit/logs -R

MODE=""
if [ "$HEADLESS" == "true" ]; then
    MODE="--headless"
fi

/isaac-sim/python.sh /home/ubuntu/ws/icar_sim_sdg/entrypoint.py --count ${COUNT} $MODE
