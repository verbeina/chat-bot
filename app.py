import re
import textwrap
from datetime import datetime

import streamlit as st

# Basic knowledge base with common Windows support topics
KNOWLEDGE_BASE = [
    {
        "pattern": r"(wifi|internet|network)",
        "title": "Network connectivity",
        "response": textwrap.dedent(
            """
            Let's check your network connection:
            1) Run **Settings > Network & Internet > Status** to see if Windows detects the connection.
            2) Try **Windows Network Troubleshooter**: `msdt.exe -id NetworkDiagnosticsWeb`.
            3) Reset the adapter: open **PowerShell as administrator** and run `netsh winsock reset` then reboot.
            4) If you're on Wi‑Fi, forget the network and reconnect after toggling Airplane mode off/on.
            """
        ),
    },
    {
        "pattern": r"(slow|performance|lag)",
        "title": "Performance issues",
        "response": textwrap.dedent(
            """
            Here are quick steps to improve performance:
            - Check **Task Manager > Startup** and disable unneeded startup apps.
            - Run **Settings > System > Storage > Storage Sense** to clear temp files.
            - Update GPU and chipset drivers via **Windows Update** or vendor tools.
            - If the disk is at 100%, toggle **SysMain** service off: `services.msc` > **SysMain** > set *Startup type* to *Manual*.
            """
        ),
    },
    {
        "pattern": r"(blue screen|bsod|crash)",
        "title": "Blue screen / crashes",
        "response": textwrap.dedent(
            """
            Troubleshooting blue screens:
            - Note the stop code (e.g., *CRITICAL_PROCESS_DIED*).
            - Boot to **Windows Recovery** > **Startup Settings** > enable **Safe Mode with Networking**.
            - Remove recent drivers or apps: **Control Panel > Programs**.
            - Collect diagnostics: run `mdsched.exe` for RAM and `sfc /scannow` in an admin Command Prompt.
            - Check **Event Viewer > Windows Logs > System** for driver or disk errors.
            """
        ),
    },
    {
        "pattern": r"(update|windows update)",
        "title": "Windows Update",
        "response": textwrap.dedent(
            """
            For update issues:
            1) Run **Settings > Update & Security > Troubleshoot > Additional troubleshooters > Windows Update**.
            2) Clear the update cache: in an admin Command Prompt run:
               - `net stop wuauserv`
               - `net stop bits`
               - Delete contents of `C:\\Windows\\SoftwareDistribution\\Download`
               - `net start wuauserv`
               - `net start bits`
            3) Restart and retry **Check for updates**.
            """
        ),
    },
    {
        "pattern": r"(password|sign in|login)",
        "title": "Sign-in problems",
        "response": textwrap.dedent(
            """
            To fix sign-in issues:
            - If you forgot the PIN, go to **Settings > Accounts > Sign-in options** and choose **I forgot my PIN**.
            - Use a local account reset disk or Microsoft Account recovery at https://account.live.com/password/reset.
            - On domain devices, ensure connection to the domain controller (VPN if remote) before signing in.
            - If the keyboard layout is wrong, press **Win + Space** to switch layouts on the sign-in screen.
            """
        ),
    },
]


def generate_response(message: str) -> str:
    """Return a Windows support reply based on keyword matching."""
    cleaned = message.lower()
    for item in KNOWLEDGE_BASE:
        if re.search(item["pattern"], cleaned):
            return f"**Topic: {item['title']}**\n\n{item['response']}"

    fallback = textwrap.dedent(
        """
        I couldn't match that to a common Windows support topic. Please share:
        - What you were doing before the issue started
        - Any error codes/messages you see
        - Recent changes (drivers, apps, hardware)

        I can then suggest the most relevant fix or command to run.
        """
    )
    return fallback


def render_chat():
    st.title("Windows Support Assistant")
    st.write("Get quick troubleshooting steps for common Windows issues.")

    with st.sidebar:
        st.header("Tips")
        st.markdown(
            """
            - Be specific about the device, version (e.g., Windows 10/11), and recent changes.
            - Describe the exact error code if available.
            - You can paste commands; the assistant will explain what they do before you run them.
            """
        )
        st.caption("Responses are guidance only. Always verify commands before running.")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    user_input = st.chat_input("Describe your Windows issue...")
    if user_input:
        st.session_state.messages.append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.markdown(user_input)

        response = generate_response(user_input)
        st.session_state.messages.append({"role": "assistant", "content": response})
        with st.chat_message("assistant"):
            st.markdown(response)

    st.caption(f"Session started at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")


if __name__ == "__main__":
    render_chat()
