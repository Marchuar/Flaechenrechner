import tkinter as tk


# ── Flächenrechner ──────────────────────────────────────────────────────────

def calculate_area():
    try:
        shape = shape_var.get()

        if shape == "Rechteck":
            a = float(entry_a.get())
            b = float(entry_b.get())
            area = a * b
            formula = f"A = a · b = {a} · {b}"
        elif shape == "Dreieck":
            a = float(entry_a.get())
            h = float(entry_b.get())
            area = (a * h) / 2
            formula = f"A = (a · h) / 2 = ({a} · {h}) / 2"
        elif shape == "Kreis":
            r = float(entry_a.get())
            area = 3.14159 * r * r
            formula = f"A = π · r² = 3.14159 · {r}²"
        else:
            area_result_label.config(text="Bitte eine Form auswählen.")
            return

        area_result_label.config(text=f"Fläche: {area:.2f}")
        area_formula_label.config(text=f"Formel: {formula}")

    except ValueError:
        area_result_label.config(text="Bitte gültige Zahlen eingeben.")
        area_formula_label.config(text="Formel:")


def update_area_inputs(*args):
    shape = shape_var.get()

    if shape == "Kreis":
        label_a.config(text="Radius r:")
        label_b.config(text="-")
        entry_b.delete(0, tk.END)
        entry_b.config(state="disabled")
    elif shape == "Rechteck":
        label_a.config(text="Seite a:")
        label_b.config(text="Seite b:")
        entry_b.config(state="normal")
    elif shape == "Dreieck":
        label_a.config(text="Grundseite a:")
        label_b.config(text="Höhe h:")
        entry_b.config(state="normal")


# ── Volumenrechner ──────────────────────────────────────────────────────────

def calculate_volume():
    try:
        shape = vol_shape_var.get()

        if shape == "Quader":
            a = float(vol_entry_a.get())
            b = float(vol_entry_b.get())
            c = float(vol_entry_c.get())
            volume = a * b * c
            formula = f"V = a · b · c = {a} · {b} · {c}"
        elif shape == "Kugel":
            r = float(vol_entry_a.get())
            volume = (4 / 3) * 3.14159 * r ** 3
            formula = f"V = (4/3) · π · r³ = (4/3) · 3.14159 · {r}³"
        else:
            vol_result_label.config(text="Bitte eine Form auswählen.")
            return

        vol_result_label.config(text=f"Volumen: {volume:.2f}")
        vol_formula_label.config(text=f"Formel: {formula}")

    except ValueError:
        vol_result_label.config(text="Bitte gültige Zahlen eingeben.")
        vol_formula_label.config(text="Formel:")


def update_volume_inputs(*args):
    shape = vol_shape_var.get()

    if shape == "Kugel":
        vol_label_a.config(text="Radius r:")
        vol_label_b.config(text="-")
        vol_label_c.config(text="-")
        vol_entry_b.delete(0, tk.END)
        vol_entry_b.config(state="disabled")
        vol_entry_c.delete(0, tk.END)
        vol_entry_c.config(state="disabled")
    elif shape == "Quader":
        vol_label_a.config(text="Seite a:")
        vol_label_b.config(text="Seite b:")
        vol_label_c.config(text="Seite c:")
        vol_entry_b.config(state="normal")
        vol_entry_c.config(state="normal")


# ── Fenster ─────────────────────────────────────────────────────────────────

root = tk.Tk()
root.title("Rechner")
root.geometry("700x350")

# Trennlinie zwischen den zwei Seiten
left_frame = tk.Frame(root, padx=20, pady=10)
left_frame.pack(side="left", fill="both", expand=True)

separator = tk.Frame(root, width=2, bg="gray")
separator.pack(side="left", fill="y", pady=10)

right_frame = tk.Frame(root, padx=20, pady=10)
right_frame.pack(side="left", fill="both", expand=True)

# ── Linke Seite: Flächenrechner ─────────────────────────────────────────────

tk.Label(left_frame, text="Flächenrechner", font=("Arial", 12, "bold")).pack(pady=(0, 5))

shape_var = tk.StringVar(value="Rechteck")
shape_var.trace_add("write", update_area_inputs)

tk.Label(left_frame, text="Form auswählen:").pack(pady=(5, 2))
tk.OptionMenu(left_frame, shape_var, "Rechteck", "Dreieck", "Kreis").pack()

label_a = tk.Label(left_frame, text="Seite a:")
label_a.pack(pady=(8, 2))
entry_a = tk.Entry(left_frame)
entry_a.pack()

label_b = tk.Label(left_frame, text="Seite b:")
label_b.pack(pady=(8, 2))
entry_b = tk.Entry(left_frame)
entry_b.pack()

tk.Button(left_frame, text="Berechnen", command=calculate_area).pack(pady=12)

area_result_label = tk.Label(left_frame, text="Fläche:")
area_result_label.pack(pady=2)

area_formula_label = tk.Label(left_frame, text="Formel:")
area_formula_label.pack(pady=2)

# ── Rechte Seite: Volumenrechner ────────────────────────────────────────────

tk.Label(right_frame, text="Volumenrechner", font=("Arial", 12, "bold")).pack(pady=(0, 5))

vol_shape_var = tk.StringVar(value="Quader")
vol_shape_var.trace_add("write", update_volume_inputs)

tk.Label(right_frame, text="Form auswählen:").pack(pady=(5, 2))
tk.OptionMenu(right_frame, vol_shape_var, "Quader", "Kugel").pack()

vol_label_a = tk.Label(right_frame, text="Seite a:")
vol_label_a.pack(pady=(8, 2))
vol_entry_a = tk.Entry(right_frame)
vol_entry_a.pack()

vol_label_b = tk.Label(right_frame, text="Seite b:")
vol_label_b.pack(pady=(8, 2))
vol_entry_b = tk.Entry(right_frame)
vol_entry_b.pack()

vol_label_c = tk.Label(right_frame, text="Seite c:")
vol_label_c.pack(pady=(8, 2))
vol_entry_c = tk.Entry(right_frame)
vol_entry_c.pack()

tk.Button(right_frame, text="Berechnen", command=calculate_volume).pack(pady=12)

vol_result_label = tk.Label(right_frame, text="Volumen:")
vol_result_label.pack(pady=2)

vol_formula_label = tk.Label(right_frame, text="Formel:")
vol_formula_label.pack(pady=2)

# ── Start ────────────────────────────────────────────────────────────────────

update_area_inputs()
update_volume_inputs()

root.mainloop()
