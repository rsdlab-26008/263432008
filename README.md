# TugBotによる環境地図作成とナビゲーションの実行手順

## 0. 実行環境
このパッケージの実行環境を示す．
・Ubuntu 22.04
・ROS2 Humble
・Ignition Gazebo

## 1. リポジトリの取得
まず，自分のワークスペースのsrcにTugBotのROSパッケージをクローンする．
ワークスペースはcolcon_wsとしているが，適宜自分の環境に合わせて書き換えること．
```bash
mkdir -p ~/colcon_ws/src
cd ~/colcon_ws/src

git clone https://github.com/rsdlab-26008/263432008.git
```

## 2. ビルド
クローンしたパッケージをビルドする．
```bash
cd ~/colcon_ws

source /opt/ros/humble/setup.bash

colcon build --symlink-install

source ~/colcon_ws/install/setup.bash
```

## 3. 環境地図の作成

3つのターミナルを使用する．

### ターミナル1
まず，GaeboとTugBotを起動する．
```bash
ros2 launch tugbot_gazebo tugbot_depot.launch.py
```

### ターミナル2
Gazeboからのトピックをブリッジするコマンドを実行する．
```bash
ros2 run ros_gz_bridge parameter_bridge \
  '/world/world_demo/model/tugbot/link/scan_front/sensor/scan_front/scan@sensor_msgs/msg/LaserScan[ignition.msgs.LaserScan' \
  --ros-args \
  -r '/world/world_demo/model/tugbot/link/scan_front/sensor/scan_front/scan:=/scan'
```

### ターミナル3
SLAMを起動する．
```bash
ros2 launch tugbot_slam slam_toolbox.launch.py
```

Ignition Gazebo内のTeleop機能を使用してTugBotを移動させ，環境地図を作成する．

TeleopのTopicは以下を指定すること．

```text
/model/tugbot/cmd_vel
```

## 4. 地図の保存
ある程度環境地図を作成することができたら，次のコマンドを実行して環境地図を保存する．
```bash
cd ~/colcon_ws/src/tugbot_ros2_pkgs/tugbot_navigation2/map

ros2 run nav2_map_server map_saver_cli -f map
```

これを実行することにより，以下のファイルが保存される．

```text
map.yaml
map.pgm
```

## 5. ナビゲーション

ナビゲーションには2つのターミナルを使用する．

### ターミナル1
まずGazeboとTugBotを起動し，トピックのブリッジを行う．
```bash
ros2 launch tugbot_gazebo tugbot_navigation_gazebo.launch.py
```

### ターミナル2
次に，ナビゲーションノードを起動する．
```bash
ros2 launch tugbot_navigation2 tugbot_navigation.launch.py
```

RViz2が起動したら，以下の順に操作する．

1. `2D Pose Estimate`でTugBotの初期位置と向きを設定する
2. `Nav2 Goal`で目標位置と向きを設定する
3. TugBotが目標地点まで走行することを確認する

この手順により，TugBotでのナビゲーションは完了である．
