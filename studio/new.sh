#!/bin/bash
# bash studio/new.sh N : make a work folder studio/work/epN
H=$(cd "$(dirname "$0")" && pwd); D=$H/work/ep$1; mkdir -p $D; cd $D; for f in $H/engine/*; do case $f in *__pycache__*) ;; *.onnx|*.bin) ln -sf $f . ;; *) cp $f .;; esac; done; echo $D
