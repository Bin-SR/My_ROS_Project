import robosuite as suite  #  robosuite 机器人环境库


def main():

    # 创建环境
    # env包含panda, Mujoco物理引擎， 桌子， 物体， 控制器， 相机， reward函数， obversation等
    env = suite.make(
        # 抓取放置任务环境PickPlace， 机器人为Panda
        env_name="PickPlace",
        robots="Panda",

        # 打开 Mujoco GUI
        has_renderer=True,
        # 离屏渲染
        has_offscreen_renderer=False,
        # observation包含末端位置， 物体位置等
        # 这里False表示obs不包含图像， 只包含数值信息, 有joint eff 等
        use_camera_obs=False,
        # 每秒20次 action
        control_freq=20,
    )

    # 初始化环境, reset()会返回初始observation
    # observation，字典类型，是机器人观察到的世界状态
    # 这也是OpenVLA的输入
    obs = env.reset()

    print("环境创建成功！")
    print("observation keys:")
    # obs.keys() 有robor0_eef_pos, robot0_eef_quat, robot0_joint_pos, robot0_joint_vel, object0_pos, object0_quat等
    # robot0_joint_pos是机械臂的关节角度， robot0_eef_pos是末端位置(夹爪在哪)， object0_pos是物体位置等
    print(obs.keys())

    # 这里的action是一个长度为7的列表，分别对应机械臂的7个关节的控制输入，数值范围在[-1, 1]之间
    # 后续AI模型本质都是输出action作为输入给环境
    print("action dimension:")
    low, high = env.action_spec

    print("action low:")
    print(low)

    print("action high:")
    print(high)

    print("action dim:")
    print(len(low))
    '''
    # 主循环
    for i in range(1000):

        # 创建 action 全零动作：机械臂不动
        action = [0.0] * len(low)

        # 让末端沿 x 方向移动
        # 这里控制的不是关节，而是末端运动， 是Operational Space Control（OSC）
        # 默认的panda controller的action含义
        # action[0] -> x方向
        # action[1] -> y方向
        # action[2] -> z方向

        # action[3] -> roll
        # action[4] -> pitch
        # action[5] -> yaw

        # action[6] -> gripper
        action[0] = 0.1


        # step()中进行IK， Mujoco物理， 碰撞， 更新世界， 最后输出新的observation， reward， done， info  
        # reward暂时不需要，在强化学习中使用
        # done，表示人物是否结束
        # 这就算整个具身智能闭环：obs->action->new_obs
        obs, reward, done, info = env.step(action)

        # 更新GUI
        env.render()

        if i % 100 == 0:
            print("step:", i)
            # 读取当前末端(即夹爪)的位置
            print("eef pos:", obs["robot0_eef_pos"])
    '''
    while True:

        action = [0.0] * len(low)

        cmd = input(
            "\n输入控制:\n"
            "w/s : x方向\n"
            "a/d : y方向\n"
            "q/e : z方向\n"
            "o : 张开夹爪\n"
            "c : 闭合夹爪\n"
            "x : 退出\n"
            ">>> "
        )

        # x方向
        if cmd == "w":
            action[0] = 0.1

        elif cmd == "s":
            action[0] = -0.1

        # y方向
        elif cmd == "a":
            action[1] = 0.1

        elif cmd == "d":
            action[1] = -0.1

        # z方向
        elif cmd == "q":
            action[2] = 0.1

        elif cmd == "e":
            action[2] = -0.1

        # 打开夹爪
        elif cmd == "o":
            action[6] = 1.0

        # 闭合夹爪
        elif cmd == "c":
            action[6] = -1.0

        elif cmd == "x":
            break

        obs, reward, done, info = env.step(action)

        env.render()

        print("eef pos:", obs["robot0_eef_pos"])

if __name__ == "__main__":
    main()