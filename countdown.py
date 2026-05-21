import tkinter as tk
from tkinter import ttk
import time
import threading
import winsound

class CountdownApp:
    def __init__(self, root):
        self.root = root
        self.root.title("倒计时器")
        self.root.geometry("480x400")
        self.root.resizable(False, False)
        self.root.configure(bg="#1e1e2e")

        self.running = False
        self.paused = False
        self.remaining_seconds = 0
        self.total_seconds = 0

        self._build_ui()

    def _build_ui(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TButton", font=("Microsoft YaHei", 12), padding=8)
        style.configure("TLabel", background="#1e1e2e", foreground="#cdd6f4")
        style.configure("TFrame", background="#1e1e2e")

        # Title
        title = tk.Label(
            self.root, text="倒 计 时 器", font=("Microsoft YaHei", 22, "bold"),
            bg="#1e1e2e", fg="#cba6f7"
        )
        title.pack(pady=(24, 8))

        # Time display
        self.time_label = tk.Label(
            self.root, text="00:00:00", font=("Consolas", 52, "bold"),
            bg="#181825", fg="#cdd6f4", width=10
        )
        self.time_label.pack(pady=(8, 4))

        # Progress bar
        self.progress = ttk.Progressbar(
            self.root, orient="horizontal", length=380, mode="determinate",
            style="TProgressbar"
        )
        self.progress.pack(pady=(4, 16))

        # Input frame
        input_frame = ttk.Frame(self.root)
        input_frame.pack(pady=(0, 12))

        ttk.Label(input_frame, text="时", font=("Microsoft YaHei", 10)).grid(row=0, column=0, padx=(0, 4))
        self.hour_var = tk.StringVar(value="0")
        self.hour_spin = ttk.Spinbox(
            input_frame, from_=0, to=99, textvariable=self.hour_var,
            width=4, font=("Microsoft YaHei", 14), justify="center"
        )
        self.hour_spin.grid(row=0, column=1, padx=(0, 12))

        ttk.Label(input_frame, text="分", font=("Microsoft YaHei", 10)).grid(row=0, column=2, padx=(0, 4))
        self.min_var = tk.StringVar(value="0")
        self.min_spin = ttk.Spinbox(
            input_frame, from_=0, to=59, textvariable=self.min_var,
            width=4, font=("Microsoft YaHei", 14), justify="center"
        )
        self.min_spin.grid(row=0, column=3, padx=(0, 12))

        ttk.Label(input_frame, text="秒", font=("Microsoft YaHei", 10)).grid(row=0, column=4, padx=(0, 4))
        self.sec_var = tk.StringVar(value="0")
        self.sec_spin = ttk.Spinbox(
            input_frame, from_=0, to=59, textvariable=self.sec_var,
            width=4, font=("Microsoft YaHei", 14), justify="center"
        )
        self.sec_spin.grid(row=0, column=5)

        # Quick preset buttons
        preset_frame = ttk.Frame(self.root)
        preset_frame.pack(pady=(0, 16))

        presets = [
            ("1 分钟", 60),
            ("3 分钟", 180),
            ("5 分钟", 300),
            ("10 分钟", 600),
            ("15 分钟", 900),
            ("30 分钟", 1800),
        ]
        for i, (text, secs) in enumerate(presets):
            btn = ttk.Button(
                preset_frame, text=text,
                command=lambda s=secs: self.set_preset(s)
            )
            btn.grid(row=0, column=i, padx=3)

        # Control buttons
        ctrl_frame = ttk.Frame(self.root)
        ctrl_frame.pack(pady=(0, 8))

        self.start_btn = ttk.Button(ctrl_frame, text="开 始", command=self.start)
        self.start_btn.grid(row=0, column=0, padx=6)

        self.pause_btn = ttk.Button(ctrl_frame, text="暂 停", command=self.pause, state="disabled")
        self.pause_btn.grid(row=0, column=1, padx=6)

        self.reset_btn = ttk.Button(ctrl_frame, text="重 置", command=self.reset)
        self.reset_btn.grid(row=0, column=2, padx=6)

    def set_preset(self, seconds):
        self.reset()
        h = seconds // 3600
        m = (seconds % 3600) // 60
        s = seconds % 60
        self.hour_var.set(str(h))
        self.min_var.set(str(m))
        self.sec_var.set(str(s))

    def _read_input(self):
        try:
            h = int(self.hour_var.get())
            m = int(self.min_var.get())
            s = int(self.sec_var.get())
        except ValueError:
            return 0
        return max(0, h * 3600 + m * 60 + s)

    def start(self):
        if self.running and self.paused:
            self.paused = False
            self._update_button_state()
            return

        total = self._read_input()
        if total <= 0:
            return

        if not self.running:
            self.remaining_seconds = total
            self.total_seconds = total
            self.running = True
            self.paused = False
            self._disable_inputs(True)
            self._update_button_state()
            self.progress["maximum"] = total
            self.progress["value"] = total
            threading.Thread(target=self._countdown, daemon=True).start()

    def pause(self):
        if self.running and not self.paused:
            self.paused = True
            self._update_button_state()

    def reset(self):
        self.running = False
        self.paused = False
        self.remaining_seconds = 0
        self.total_seconds = 0
        self.time_label.config(text="00:00:00")
        self.progress["value"] = 0
        self._disable_inputs(False)
        self._update_button_state()

    def _disable_inputs(self, disabled):
        state = "disabled" if disabled else "normal"
        self.hour_spin.config(state=state)
        self.min_spin.config(state=state)
        self.sec_spin.config(state=state)

    def _update_button_state(self):
        if self.running and not self.paused:
            self.start_btn.config(state="disabled", text="开 始")
            self.pause_btn.config(state="normal", text="暂 停")
        elif self.running and self.paused:
            self.start_btn.config(state="normal", text="继 续")
            self.pause_btn.config(state="disabled", text="暂 停")
        else:
            self.start_btn.config(state="normal", text="开 始")
            self.pause_btn.config(state="disabled", text="暂 停")

    def _fmt_time(self, s):
        h = s // 3600
        m = (s % 3600) // 60
        sec = s % 60
        return f"{h:02d}:{m:02d}:{sec:02d}"

    def _countdown(self):
        while self.remaining_seconds > 0 and self.running:
            if not self.paused:
                self.root.after(0, self._update_display)
                time.sleep(0.1)
                self.remaining_seconds -= 0.1
                self.remaining_seconds = max(0, self.remaining_seconds)
            else:
                time.sleep(0.1)

        if self.running and self.remaining_seconds <= 0:
            self.root.after(0, self._finished)

    def _update_display(self):
        secs = int(self.remaining_seconds)
        self.time_label.config(text=self._fmt_time(secs))
        self.progress["value"] = self.remaining_seconds

    def _finished(self):
        self.time_label.config(text="00:00:00")
        self.progress["value"] = 0
        self.running = False
        self.paused = False
        self._disable_inputs(False)
        self._update_button_state()
        self._flash_alert()

    def _flash_alert(self):
        def flash():
            colors = ["#f38ba8", "#1e1e2e"]
            for i in range(8):
                self.root.configure(bg=colors[i % 2])
                self.time_label.configure(bg=colors[i % 2])
                time.sleep(0.3)
            self.root.configure(bg="#1e1e2e")
            self.time_label.configure(bg="#181825")

        threading.Thread(target=lambda: (winsound.MessageBeep(0xFFFFFFFF), flash()), daemon=True).start()


def main():
    root = tk.Tk()
    app = CountdownApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
