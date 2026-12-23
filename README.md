cat << 'EOF' > ~/ros2_ws/src/coffee_recipe/README.md
# coffee_recipe

![test](https://github.com/nsiro400/coffee_recipe/actions/workflows/test.yml/badge.svg)

コーヒー豆の重さから、ハンドドリップの抽出レシピ（総湯量、蒸らし、2投目、3投目の湯量）を計算して配信する ROS 2 パッケージです。

## ノードとトピック

### `recipe_calculator`
コーヒー豆の重さ（g）を受け取り、比率 1:15 に基づく抽出レシピを計算して出力します。0 以下の値が入力された場合は警告ログを出力して無視します。

- サブスクライブするトピック
  - `/beans_weight` (`std_msgs/msg/Float64`): コーヒー豆の重さ（g）
- パブリッシュするトピック
  - `/brew_recipe` (`std_msgs/msg/String`): 計算された抽出レシピ

## 使い方

端末 1 でノードを起動します。

```bash
$ ros2 run coffee_recipe recipe_calculator
```

端末 2 で出力トピックを監視します。

```bash
$ ros2 topic echo /brew_recipe
```

端末 3 でコーヒー豆の重さ（例: 15.0 g）を送信します。

```bash
$ ros2 topic pub --once /beans_weight std_msgs/msg/Float64 "data: 15.0"
```

端末 2 に以下のように表示されます。

```text
data: 'Total: 225.0 ml | Bloom: 45.0 ml | 2nd: 90.0 ml | 3rd: 90.0 ml'
---
```

## 動作環境

- OS: Ubuntu 24.04 LTS
- ROS 2: Jazzy Jalisco

## ライセンス

- このソフトウェアパッケージは、3条項BSDライセンスの下、再頒布および使用が許可されます。
- © 2026 Shiro Nagashima
EOF
