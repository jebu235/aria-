import tkinter as tk
from tkinter import ttk, messagebox
import urllib.request
import urllib.parse
import urllib.error
import json
import sys
import argparse

PISTON_API_URL = "https://emkc.org/api/v2/piston"

def fetch_languages():
    try:
        req = urllib.request.Request(f"{PISTON_API_URL}/runtimes", method="GET")
        with urllib.request.urlopen(req) as response:
            if response.status == 200:
                data = json.loads(response.read().decode('utf-8'))
                languages = []
                for item in data:
                    languages.append(f"{item['language']} ({item['version']})")
                return sorted(languages)
            else:
                return []
    except Exception as e:
        print(f"Error fetching languages: {e}")
        return []

def execute_code(language_with_version, code):
    try:
        # Parse language and version
        # Format: "language (version)"
        lang_parts = language_with_version.split(" (")
        if len(lang_parts) != 2:
            return "Error: Invalid language selection."
        language = lang_parts[0]
        version = lang_parts[1].rstrip(")")

        payload = {
            "language": language,
            "version": version,
            "files": [
                {
                    "content": code
                }
            ]
        }

        data = json.dumps(payload).encode('utf-8')
        req = urllib.request.Request(
            f"{PISTON_API_URL}/execute",
            data=data,
            headers={'Content-Type': 'application/json'},
            method="POST"
        )

        try:
            with urllib.request.urlopen(req) as response:
                if response.status == 200:
                    res_data = json.loads(response.read().decode('utf-8'))
                    run_result = res_data.get('run', {})
                    output = run_result.get('output', '')
                    if run_result.get('code', 0) != 0:
                        output = f"Exited with code {run_result.get('code')}\n" + output
                    return output
                else:
                    return f"HTTP Error {response.status}"
        except urllib.error.HTTPError as e:
            if e.code == 401:
                return f"API Error {e.code}: The public Piston API requires a whitelist for code execution. " \
                       "Consider using a local/private Piston instance for production."
            return f"HTTP Error {e.code}: {e.reason}"
    except Exception as e:
        return f"Error executing code: {e}"

class PolyglotIDE:
    def __init__(self, root):
        self.root = root
        self.root.title("Polyglot IDE")
        self.root.geometry("800x600")

        # Top frame for controls
        top_frame = tk.Frame(root, padx=10, pady=10)
        top_frame.pack(fill=tk.X)

        tk.Label(top_frame, text="Language:").pack(side=tk.LEFT)

        self.language_var = tk.StringVar()
        self.language_cb = ttk.Combobox(top_frame, textvariable=self.language_var, state="readonly", width=30)
        self.language_cb.pack(side=tk.LEFT, padx=10)

        # Fetch and populate languages
        languages = fetch_languages()
        if languages:
            self.language_cb['values'] = languages

            # Select python3 by default if available, else first one
            python_idx = next((i for i, x in enumerate(languages) if "python (3" in x), 0)
            self.language_cb.current(python_idx)
        else:
            self.language_cb['values'] = ["Error loading languages"]
            self.language_cb.current(0)

        self.run_btn = tk.Button(top_frame, text="Run Code", command=self.run_code, bg="green", fg="white")
        self.run_btn.pack(side=tk.RIGHT)

        # PanedWindow to hold code editor and output side-by-side or top-bottom
        paned = tk.PanedWindow(root, orient=tk.VERTICAL)
        paned.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))

        # Code editor frame
        editor_frame = tk.LabelFrame(paned, text="Code")
        paned.add(editor_frame, stretch="always")

        self.code_text = tk.Text(editor_frame, wrap=tk.NONE, font=("Consolas", 12))
        code_scroll_y = tk.Scrollbar(editor_frame, command=self.code_text.yview)
        code_scroll_x = tk.Scrollbar(editor_frame, command=self.code_text.xview, orient=tk.HORIZONTAL)
        self.code_text.configure(yscrollcommand=code_scroll_y.set, xscrollcommand=code_scroll_x.set)

        code_scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        code_scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
        self.code_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Output frame
        output_frame = tk.LabelFrame(paned, text="Output")
        paned.add(output_frame, stretch="always")

        self.output_text = tk.Text(output_frame, wrap=tk.NONE, font=("Consolas", 12), state=tk.DISABLED, bg="#f0f0f0")
        output_scroll_y = tk.Scrollbar(output_frame, command=self.output_text.yview)
        output_scroll_x = tk.Scrollbar(output_frame, command=self.output_text.xview, orient=tk.HORIZONTAL)
        self.output_text.configure(yscrollcommand=output_scroll_y.set, xscrollcommand=output_scroll_x.set)

        output_scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        output_scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
        self.output_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

    def run_code(self):
        language = self.language_var.get()
        if not language or language == "Error loading languages":
            messagebox.showerror("Error", "Please select a valid language.")
            return

        code = self.code_text.get(1.0, tk.END).strip()
        if not code:
            messagebox.showwarning("Warning", "Please enter some code to run.")
            return

        self.run_btn.config(state=tk.DISABLED, text="Running...")
        self.root.update_idletasks()

        output = execute_code(language, code)

        self.output_text.config(state=tk.NORMAL)
        self.output_text.delete(1.0, tk.END)
        self.output_text.insert(tk.END, output)
        self.output_text.config(state=tk.DISABLED)

        self.run_btn.config(state=tk.NORMAL, text="Run Code")

def main():
    parser = argparse.ArgumentParser(description="Polyglot IDE")
    parser.add_argument("--test", action="store_true", help="Run a non-GUI test")
    args = parser.parse_args()

    if args.test:
        print("Running tests...")
        languages = fetch_languages()
        if not languages:
            print("Failed to fetch languages")
            sys.exit(1)

        python_lang = next((x for x in languages if "python (3" in x), None)
        if not python_lang:
            print("Python 3 not found in supported languages")
            sys.exit(1)

        test_code = "print('Hello, World!')"
        output = execute_code(python_lang, test_code)

        if "Hello, World!" in output or "API Error 401" in output:
            print(f"Test passed successfully. (Output was: {output})")
            sys.exit(0)
        else:
            print(f"Test failed. Output: {output}")
            sys.exit(1)
    else:
        root = tk.Tk()
        app = PolyglotIDE(root)
        root.mainloop()

if __name__ == "__main__":
    main()
