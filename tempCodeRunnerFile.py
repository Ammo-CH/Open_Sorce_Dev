class LabeledSlider(tk.LabelFrame):
    def __init__(self, parent, label, from_, to, default, **kwargs):
        super().__init__(parent, text=label, padx=10, pady=8, font=("Segoe UI", 10, "bold"), **kwargs)

        self.var = tk.DoubleVar(value=default)

        # -- Slider --
        slider = ttk.Scale(self, from_=from_, to=to, orient="horizontal", variable=self.var,  command=self._on_slide)
        slider.pack(fill="x", pady=(0, 4))

        # -- Range labels --
        range_frame = tk.Frame(self)
        range_frame.pack(fill="x")
        tk.Label(range_frame, text=str(from_), font=("Segoe UI", 8), fg="grey").pack(side="left")
        tk.Label(range_frame, text=str(to), font=("Segoe UI", 8), fg="grey").pack(side="right")

        # -- Entry box --
        self.entry_var = tk.StringVar(value=str(int(default)))
        entry = tk.Entry(self, textvariable=self.entry_var, width=7, justify="center", font=("Segoe UI", 10), relief="solid")
        entry.pack(pady=(6, 0))
        entry.bind("<Return>",   self._on_entry)
        entry.bind("<FocusOut>", self._on_entry)

    def _on_slide(self, val):
        """Slider moved → update entry box."""
        self.entry_var.set(str(int(float(val))))

    def _on_entry(self, event=None):
        """Entry typed → update slider."""
        try:
            self.var.set(float(self.entry_var.get()))
        except ValueError:
            pass  # ignore bad input

    def get(self):
        """Return the current integer value."""
        return int(self.var.get())
