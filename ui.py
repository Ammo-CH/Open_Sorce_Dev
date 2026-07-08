import tkinter as tk
from tkinter import ttk
import pickle
import numpy as np
import os

# ── Load the saved model ──────────────────────────────────────────
MODEL_PATH = os.path.join(os.path.dirname(__file__), "model", "model.pkl")
with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)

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


# ════════════════════════════════════════════════════════════════
#  Main Window
# ════════════════════════════════════════════════════════════════
root = tk.Tk()
root.title("House Price Predictor")
root.resizable(False, False)
root.configure(bg="#F4F6FB")

# ── Title ────────────────────────────────────────────────────────
title_frame = tk.Frame(root, bg="#F4F6FB")
title_frame.pack(pady=(20, 10))

tk.Label(title_frame, text="🏠 House Price Predictor", font=("Georgia", 18, "bold"), bg="#F4F6FB").pack()
tk.Label(title_frame, text="Adjust the sliders and click Predict", font=("Segoe UI", 10), fg="grey", bg="#F4F6FB").pack()

# ── Three sliders ─────────────────────────────────────────────────
sliders_frame = tk.Frame(root, bg="#F4F6FB")
sliders_frame.pack(padx=30, pady=10)

area_slider    = LabeledSlider(sliders_frame, "GrLivArea  (sq ft)", from_=334, to=5642, default=1500, bg="#F4F6FB")
bedroom_slider = LabeledSlider(sliders_frame, "BedroomAbvGr  (Bedrooms)", from_=0, to=8, default=3, bg="#F4F6FB")
bath_slider    = LabeledSlider(sliders_frame, "FullBath  (Full Bathrooms)", from_=0, to=4, default=2, bg="#F4F6FB")

# Place side-by-side
area_slider   .grid(row=0, column=0, padx=10, pady=6, sticky="ew")
bedroom_slider.grid(row=0, column=1, padx=10, pady=6, sticky="ew")
bath_slider   .grid(row=0, column=2, padx=10, pady=6, sticky="ew")

# ── Predict button ────────────────────────────────────────────────
result_var = tk.StringVar(value="—")

def predict():
    features = np.array([[area_slider.get(), bedroom_slider.get(), bath_slider.get()]])
    price = float(model.predict(features)[0])
    result_var.set(f"${max(price, 0):,.0f}")

tk.Button(root, text="Predict Sale Price", command=predict, font=("Segoe UI", 12, "bold"), bg="#5B5FEF", fg="white", relief="flat", padx=20, pady=10, cursor="hand2").pack(pady=(10, 6))

# ── Result label ──────────────────────────────────────────────────
tk.Label(root, text="Estimated Sale Price", font=("Segoe UI", 10), fg="grey", bg="#F4F6FB").pack()
tk.Label(root, textvariable=result_var, font=("Georgia", 32, "bold"), fg="#5B5FEF", bg="#F4F6FB").pack(pady=(4, 20))

root.mainloop()