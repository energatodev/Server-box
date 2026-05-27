import os
import subprocess

cmd = ["alacritty"]
# cmd.extend(["-e", "bash", "-c", "echo 'Hello'; exec $SHELL"])


# subprocess.Popen(cmd, stdout=subprocess.PIPE)
def StartServer():
    cmd.extend(["-e", "bash", "-c", "echo 'server on'; exec $SHELL"])
    print("Starting Server")
    subprocess.Popen(cmd, stdout=subprocess.PIPE)


def StopServer():

    cmd.extend(["-e", "bash", "-c", "echo 'server off'; exec $SHELL"])
    print("Stopping Server")
    subprocess.Popen(cmd, stdout=subprocess.PIPE)

def ExitApp():
    print("Exiting App")
    os.quit()
