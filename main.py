import tkinter as tk


def calculate():
    try:
        shape = shape_var.get()

        if shape == "Rechteck":
            a = float(entry_a.get())
            b = float(entry_b.get())
            area = a * b
            formula = f"A = a · b = {a} · {b}"
            history_entry = f"Rechteck: {a} * {b} = {area:.2f}"
        elif shape == "Dreieck":
            a = float(entry_a.get())
            h = float(entry_b.get())
            area = (a * h) / 2
            formula = f"A = (a · h) / 2 = ({a} · {h}) / 2"
            history_entry = f"Dreieck: ({a} * {h}) / 2 = {area:.2f}"
        elif shape == "Kreis":
            r = float(entry_a.get())
            area = 3.14159 * r * r
            formula = f"A = π · r² = 3.14159 · {r}²"
            history_entry = f"Kreis: π * {r} * {r} = {area:.2f}"
        else:
            result_label.config(text="Bitte eine Form auswählen.")
            return

        result_label.config(text=f"Fläche: {area:.2f}")
        formula_label.config(text=f"Formel: {formula}")

        history_text.config(state="normal")
        history_text.insert(tk.END, history_entry + "\n")
        history_text.config(state="disabled")
        history_text.see(tk.END)

    except ValueError:
        result_label.config(text="Bitte gültige Zahlen eingeben.")
        formula_label.config(text="Formel:")


def update_inputs(*args):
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


def clear_history():
    history_text.config(state="normal")
    history_text.delete("1.0", tk.END)
    history_text.config(state="disabled")


root = tk.Tk()
root.title("Flaechenrechner")
root.geometry("650x320")

# --- Left panel ---
left_frame = tk.Frame(root)
left_frame.pack(side=tk.LEFT, fill=tk.BOTH, padx=10, pady=10)

shape_var = tk.StringVar(value="Rechteck")
shape_var.trace_add("write", update_inputs)

tk.Label(left_frame, text="Form auswählen:").pack(pady=(10, 5))
shape_menu = tk.OptionMenu(left_frame, shape_var, "Rechteck", "Dreieck", "Kreis")
shape_menu.pack()

label_a = tk.Label(left_frame, text="Seite a:")
label_a.pack(pady=(10, 5))
entry_a = tk.Entry(left_frame)
entry_a.pack()

label_b = tk.Label(left_frame, text="Seite b:")
label_b.pack(pady=(10, 5))
entry_b = tk.Entry(left_frame)
entry_b.pack()

calc_button = tk.Button(left_frame, text="Berechnen", command=calculate)
calc_button.pack(pady=15)

result_label = tk.Label(left_frame, text="Fläche:")
result_label.pack(pady=5)

formula_label = tk.Label(left_frame, text="Formel:")
formula_label.pack(pady=5)

# --- Right panel ---
right_frame = tk.Frame(root)
right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=10)

tk.Label(right_frame, text="Berechnungsverlauf:").pack(anchor="w")

history_text = tk.Text(right_frame, state="disabled", width=30, wrap=tk.WORD)
history_text.pack(fill=tk.BOTH, expand=True)

clear_button = tk.Button(right_frame, text="Verlauf löschen", command=clear_history)
clear_button.pack(pady=(5, 0))

update_inputs()

root.mainloop()
