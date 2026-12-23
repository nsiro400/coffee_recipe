#!/bin/bash
# SPDX-FileCopyrightText: 2026 Shiro Nagashima
# SPDX-License-Identifier: BSD-3-Clause

dir=~
[ "$1" != "" ] && dir="$1"

cd "$dir/ros2_ws"
source /opt/ros/jazzy/setup.bash
colcon build --packages-select coffee_recipe
source install/setup.bash

ros2 run coffee_recipe recipe_calculator > /tmp/coffee_recipe.log 2>&1 &
NODE_PID=$!
sleep 2

timeout 10 ros2 topic echo /brew_recipe --once > /tmp/coffee_echo.log 2>&1 &
ECHO_PID=$!
sleep 1

ros2 topic pub --once /beans_weight std_msgs/msg/Float64 "data: 15.0"
wait $ECHO_PID

kill $NODE_PID 2>/dev/null

cat /tmp/coffee_recipe.log
cat /tmp/coffee_echo.log
grep -q "Total: 225.0 ml | Bloom: 45.0 ml | 2nd: 90.0 ml | 3rd: 90.0 ml" /tmp/coffee_echo.log
