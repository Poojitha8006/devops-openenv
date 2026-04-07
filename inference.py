import os
from my_env import DevOpsEnv, DevOpsAction

TASK_NAME = "fix_multi_system"
BENCHMARK = "devops_env"
MODEL_NAME = os.getenv("MODEL_NAME", "demo-model")


def log_start():
    print(f"[START] task={TASK_NAME} env={BENCHMARK} model={MODEL_NAME}")


def log_step(step, action, reward, done):
    print(f"[STEP] step={step} action={action} reward={reward:.2f} done={str(done).lower()} error=null")


def log_end(success, steps, score, rewards):
    rewards_str = ",".join(f"{r:.2f}" for r in rewards)
    print(f"[END] success={str(success).lower()} steps={steps} score={score:.2f} rewards={rewards_str}")


def main():
    env = DevOpsEnv()
    rewards = []
    steps = 0

    log_start()

    env.reset()

    actions = ["check_logs", "fix_database", "kill_process", "restart_service"]

    for action in actions:
        result = env.step(DevOpsAction(action=action))
        steps += 1
        rewards.append(result.reward)
        log_step(steps, action, result.reward, result.done)

    score = sum(rewards)
    success = result.done

    log_end(success, steps, score, rewards)


if __name__ == "__main__":
    main()