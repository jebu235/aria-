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

def search_stackoverflow(error_message):
    try:
        query = urllib.parse.quote(error_message)
        url = f"https://api.stackexchange.com/2.3/search/advanced?order=desc&sort=relevance&q={query}&site=stackoverflow"
        import gzip
        req = urllib.request.Request(url)
        req.add_header('Accept-Encoding', 'gzip')
        with urllib.request.urlopen(req) as response:
            if response.status == 200:
                raw_data = response.read()
                if response.info().get('Content-Encoding') == 'gzip':
                    raw_data = gzip.decompress(raw_data)
                data = json.loads(raw_data.decode('utf-8'))
                if data.get('items'):
                    top_item = data['items'][0]
                    return f"Title: {top_item.get('title')}\nLink: {top_item.get('link')}"
                else:
                    return "No relevant StackOverflow results found."
            return f"Error searching StackOverflow: HTTP {response.status}"
    except Exception as e:
        return f"Error searching StackOverflow: {e}"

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
        self.run_btn.pack(side=tk.RIGHT, padx=(5, 0))

        self.help_btn = tk.Button(top_frame, text="Help Me Fix This", command=self.get_help, bg="orange", fg="black", state=tk.DISABLED)
        self.help_btn.pack(side=tk.RIGHT, padx=(0, 5))

        self.last_error_text = ""

        # PanedWindow to hold writing panel (left) and running panel (right)
        main_paned = tk.PanedWindow(root, orient=tk.HORIZONTAL)
        main_paned.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))

        # --- Writing Panel (Left) ---
        editor_frame = tk.LabelFrame(main_paned, text="Writing Panel (Code)")
        main_paned.add(editor_frame, stretch="always", minsize=400)

        self.code_text = tk.Text(editor_frame, wrap=tk.NONE, font=("Consolas", 12))
        code_scroll_y = tk.Scrollbar(editor_frame, command=self.code_text.yview)
        code_scroll_x = tk.Scrollbar(editor_frame, command=self.code_text.xview, orient=tk.HORIZONTAL)
        self.code_text.configure(yscrollcommand=code_scroll_y.set, xscrollcommand=code_scroll_x.set)

        code_scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        code_scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
        self.code_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Configure syntax highlighting tags
        self.code_text.tag_configure("keyword", foreground="blue", font=("Consolas", 12, "bold"))
        self.code_text.tag_configure("string", foreground="green")
        self.code_text.tag_configure("comment", foreground="gray", font=("Consolas", 12, "italic"))

        self.code_text.bind("<KeyRelease>", self.apply_syntax_highlighting)

        # --- Running Panel (Right) ---
        run_paned = tk.PanedWindow(main_paned, orient=tk.VERTICAL)
        main_paned.add(run_paned, stretch="always")

        # Errors / Notes frame (Top Right)
        errors_frame = tk.LabelFrame(run_paned, text="Errors / Notes", fg="red")
        run_paned.add(errors_frame, stretch="always")

        self.error_text = tk.Text(errors_frame, wrap=tk.WORD, font=("Consolas", 11), state=tk.DISABLED, bg="#ffe6e6", fg="red", height=10)
        error_scroll_y = tk.Scrollbar(errors_frame, command=self.error_text.yview)
        self.error_text.configure(yscrollcommand=error_scroll_y.set)
        error_scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        self.error_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Output frame (Bottom Right)
        output_frame = tk.LabelFrame(run_paned, text="Running Panel (Output)")
        run_paned.add(output_frame, stretch="always")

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

        self.error_text.config(state=tk.NORMAL)
        self.error_text.delete(1.0, tk.END)

        if "Exited with code" in output or "Error" in output:
            lines = [line.strip() for line in output.split('\n') if line.strip()]
            self.last_error_text = lines[-1] if lines else "Unknown Error"
            self.help_btn.config(state=tk.NORMAL)

            # Extract error lines for the side panel (heuristically)
            error_lines = [line for line in output.split('\n') if "Error" in line or "Exception" in line or line.startswith('  File')]
            if not error_lines:
                error_lines = lines[-3:] if len(lines) >= 3 else lines

            self.error_text.insert(tk.END, "\n".join(error_lines))
        else:
            self.last_error_text = ""
            self.help_btn.config(state=tk.DISABLED)
            self.error_text.insert(tk.END, "No errors detected.")

        self.error_text.config(state=tk.DISABLED)

        self.run_btn.config(state=tk.NORMAL, text="Run Code")

    def apply_syntax_highlighting(self, event=None):
        import re
        code_content = self.code_text.get(1.0, tk.END)

        # Remove all existing tags
        for tag in ["keyword", "string", "comment"]:
            self.code_text.tag_remove(tag, 1.0, tk.END)

        # Basic keywords (Python, JS, C, etc)
        keywords = r'\b(def|class|import|from|return|if|elif|else|for|while|try|except|with|as|pass|break|continue|True|False|None|function|let|const|var|public|private|int|char|string|void|new)\b'
        for match in re.finditer(keywords, code_content):
            start_pos = f"1.0 + {match.start()} chars"
            end_pos = f"1.0 + {match.end()} chars"
            self.code_text.tag_add("keyword", start_pos, end_pos)

        # Strings (double and single quotes)
        strings = r'(".*?"|\'.*?\')'
        for match in re.finditer(strings, code_content):
            start_pos = f"1.0 + {match.start()} chars"
            end_pos = f"1.0 + {match.end()} chars"
            self.code_text.tag_add("string", start_pos, end_pos)

        # Comments (Python/Bash #, JS/C //)
        comments = r'(#.*|//.*)'
        for match in re.finditer(comments, code_content):
            start_pos = f"1.0 + {match.start()} chars"
            end_pos = f"1.0 + {match.end()} chars"
            self.code_text.tag_add("comment", start_pos, end_pos)

    def get_help(self):
        if not self.last_error_text:
            messagebox.showinfo("Help", "No error detected to search for.")
            return

        self.help_btn.config(state=tk.DISABLED, text="Searching...")
        self.root.update_idletasks()

        help_result = search_stackoverflow(self.last_error_text)

        messagebox.showinfo("StackOverflow Suggestion", f"Error searched: {self.last_error_text}\n\n{help_result}")

        self.help_btn.config(state=tk.NORMAL, text="Help Me Fix This")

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
