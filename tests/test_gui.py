"""Ejecutar con xvfb-run en Linux o una sesión gráfica local."""
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
import paises as p

try:
    import tkinter as tk
    from tkinter import ttk
except ImportError:
    tk = None

@unittest.skipUnless(tk and (os.name == 'nt' or os.environ.get('DISPLAY') or __import__('sys').platform == 'darwin'), 'Requiere Tkinter y pantalla')
class GuiTests(unittest.TestCase):
    def test_table_filter_and_invalid_range(self):
        def descendants(widget):
            for child in widget.winfo_children():
                yield child
                yield from descendants(child)

        def inspect(root):
            try:
                root.update_idletasks()
                widgets = list(descendants(root))
                table = next(w for w in widgets if isinstance(w, ttk.Treeview))
                entries = [w for w in widgets if isinstance(w, ttk.Entry) and not isinstance(w, ttk.Combobox)]
                apply = next(w for w in widgets if isinstance(w, ttk.Button) and w.cget('text') == 'Aplicar')
                self.assertEqual(len(table.get_children()), 2)
                entries[0].insert(0, 'PERU')
                apply.invoke()
                self.assertEqual(len(table.get_children()), 1)
                self.assertEqual(table.item(table.get_children()[0], 'values')[0], 'Perú')
                entries[2].insert(0, '10')
                entries[3].insert(0, '1')
                with patch('tkinter.messagebox.showerror') as error:
                    apply.invoke()
                    error.assert_called_once()
                self.assertEqual(len(table.get_children()), 1)
            finally:
                root.destroy()

        with TemporaryDirectory() as folder, patch.object(tk.Tk, 'mainloop', inspect):
            p.ventana([p.crear_pais('Perú', '1', '2', 'América'), p.crear_pais('Japón', '3', '4', 'Asia')], Path(folder) / 'test.csv')
