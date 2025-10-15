#!/usr/bin/env bash

sudo chown ubuntu /isaac-sim/kit/cache -R
sudo chown ubuntu /isaac-sim/kit/data -R
sudo chown ubuntu /isaac-sim/kit/logs -R

/isaac-sim/isaac-sim.sh
