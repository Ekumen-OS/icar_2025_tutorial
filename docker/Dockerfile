ARG ISAAC_SIM_VERSION=5.0.0

FROM nvcr.io/nvidia/isaac-sim:${ISAAC_SIM_VERSION} AS icar_workshop_isaac

ARG USER=ubuntu
ARG GROUP=ubuntu

ENV TERM=linux
ENV DEBIAN_FRONTEND=noninteractive
RUN echo 'debconf debconf/frontend select Noninteractive' | debconf-set-selections

# System setup and apt-requirements
COPY --link docker/apt-requirements.txt /apt-requirements.txt
RUN apt-get update && \
   apt-get install --no-install-recommends -y $(cat /apt-requirements.txt) && \
   rm -rf /var/lib/apt/lists/*
RUN rm /apt-requirements.txt

# Give the user passwordless sudo access
RUN echo "$USER ALL=NOPASSWD: ALL" >> /etc/sudoers.d/$USER

RUN mkdir -p /output

USER $USER:$GROUP

ENV USER_WS=/home/$USER/ws

WORKDIR $USER_WS

# Change isaac-sim's ownership
RUN sudo mkdir -p /isaac-sim/kit/exts/omni.gpu_foundation/cache/nv_shadercache
RUN sudo chown -R $USER:$GROUP /isaac-sim/kit/exts/omni.gpu_foundation/cache/nv_shadercache

#
# Final setup of the workspace
COPY --chown=root:root docker/entrypoint.sh $USER_WS/entrypoint.sh

CMD ["/bin/bash"]
