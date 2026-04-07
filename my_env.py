from pydantic import BaseModel


class DevOpsAction(BaseModel):
    action: str
    service: str = ""


class DevOpsObservation(BaseModel):
    service: str
    status: str
    logs: str


class StepResult:
    def __init__(self, observation, reward, done):
        self.observation = observation
        self.reward = reward
        self.done = done


class DevOpsEnv:

    def __init__(self):
        self.reset()

    def reset(self):
        self.service = "nginx"
        self.status = "stopped"
        self.logs = "Error: DB connection failed + Port 80 already in use"

        # Progress flags
        self.checked_logs = False
        self.db_fixed = False
        self.killed_process = False

        return StepResult(
            DevOpsObservation(
                service=self.service,
                status=self.status,
                logs=self.logs
            ),
            reward=0.0,
            done=False
        )

    def step(self, action: DevOpsAction):
        reward = 0.0
        done = False

        if action.action == "check_logs":
            self.checked_logs = True
            self.logs = "Detected: DB issue + Port conflict"
            reward = 0.2

        elif action.action == "fix_database" and self.checked_logs:
            self.db_fixed = True
            self.logs = "Database connection restored"
            reward = 0.3

        elif action.action == "kill_process" and self.db_fixed:
            self.killed_process = True
            self.logs = "Port 80 freed"
            reward = 0.2

        elif action.action == "restart_service" and self.killed_process:
            self.status = "running"
            self.logs = "System fully operational"
            reward = 0.3
            done = True

        else:
            self.logs = "Invalid or out-of-order action"

        return StepResult(
            DevOpsObservation(
                service=self.service,
                status=self.status,
                logs=self.logs
            ),
            reward=reward,
            done=done
        )

    def state(self):
        return {
            "service": self.service,
            "status": self.status,
            "logs": self.logs
        }