import time
import robosuite as suite


def main():

    env = suite.make(
        env_name="PickPlace",
        robots="Panda",
        has_renderer=True,
        has_offscreen_renderer=False,
        use_camera_obs=False,
        control_freq=20,
    )

    obs = env.reset()

    low, high = env.action_spec

    print("开始自动抓取...")

    # -----------------------------
    # 阶段1：向前移动
    # -----------------------------
    for i in range(80):

        action = [0.0] * len(low)

        # x方向前进
        action[0] = 0.1

        obs, reward, done, info = env.step(action)

        env.render()

    # -----------------------------
    # 阶段2：下降
    # -----------------------------
    for i in range(40):

        action = [0.0] * len(low)

        # z方向下降
        action[2] = -0.1

        obs, reward, done, info = env.step(action)

        env.render()

    # -----------------------------
    # 阶段3：闭合夹爪
    # -----------------------------
    for i in range(40):

        action = [0.0] * len(low)

        # 闭合夹爪
        action[6] = -1.0

        obs, reward, done, info = env.step(action)

        env.render()

    # -----------------------------
    # 阶段4：抬起
    # -----------------------------
    for i in range(60):

        action = [0.0] * len(low)

        # 向上抬起
        action[2] = 0.1

        obs, reward, done, info = env.step(action)

        env.render()

    print("抓取结束")

    time.sleep(5)


if __name__ == "__main__":
    main()