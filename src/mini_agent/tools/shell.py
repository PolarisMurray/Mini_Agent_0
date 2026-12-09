from mini_agent.sandbox import SANDBOX


def run_bash(command):
    # The sandbox owns cwd, env, timeout, resource limits and output size.
    # It also keeps .env secrets (e.g. DEEPSEEK_API_KEY) out of the shell.
    return SANDBOX.run(command).to_text()
