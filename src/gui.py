#!/usr/bin/python3
"""Native window for the coding trainer (GTK 3). Run: /usr/bin/python3 src/gui.py"""
import datetime
import re
import threading

import gi

gi.require_version("Gtk", "3.0")
gi.require_version("Gdk", "3.0")
gi.require_version("GdkPixbuf", "2.0")
from gi.repository import Gdk, GdkPixbuf, Gio, GLib, Gtk, Pango  # noqa: E402

import trainer  # noqa: E402

NAMES = {"c": "C", "cpp": "C++", "py": "Python", "rs": "Rust"}

PALETTES = {
    "light": dict(bg="#fafafa", panel="#ffffff", text="#1d1d1f", muted="#666666", border="#dddddd",
                  input_border="#cccccc", hover="#f0f0f0", active="#e3eefb", code_bg="#f0f0f0",
                  accent="#0a66c2", disabled="#999999", dot="#dddddd", ok="#2e9e44",
                  tab_bg="#1d1d1f", tab_fg="#ffffff", result_bg="#1d1d1f"),
    "dark": dict(bg="#16181c", panel="#1e2126", text="#e6e6e6", muted="#9aa0a6", border="#33373d",
                 input_border="#444a52", hover="#2a2e34", active="#1f3550", code_bg="#2a2e34",
                 accent="#2f7de1", disabled="#555555", dot="#444a52", ok="#3fb950",
                 tab_bg="#e6e6e6", tab_fg="#16181c", result_bg="#0d0f12"),
}

CSS = """
window, .main {{ background-color: {bg}; color: {text}; }}
.sidebar, .sidebar list, .sidebar row {{ background-color: {panel}; color: {text}; }}
.sidebar {{ border-right: 1px solid {border}; }}
.app-title {{ font-weight: bold; font-size: 12pt; }}
.set-header {{ color: {muted}; font-size: 8pt; font-weight: 600; }}
.set-header.current {{ color: {accent}; }}
.set-title {{ color: {muted}; font-size: 8pt; }}
.sidebar row.prob {{ border-radius: 4px; }}
.sidebar row.prob:hover {{ background-color: {hover}; }}
.sidebar row.prob:selected {{ background-color: {active}; color: {text}; }}
.dot {{ color: {dot}; font-size: 7pt; }}
.dot.ok {{ color: {ok}; }}
.statement {{ background-color: {bg}; color: {text}; }}
.codeblock {{ background-color: {code_bg}; border-radius: 4px; padding: 8px 10px; font-family: monospace; }}
.editor-pane {{ border-left: 1px solid {border}; }}
button.lang-tab {{ background-image: none; background-color: {panel}; color: {text};
                   border: 1px solid {input_border}; border-radius: 4px; padding: 2px 12px; box-shadow: none; }}
button.lang-tab label {{ color: {text}; }}
button.lang-tab.active {{ background-color: {tab_bg}; border-color: {tab_bg}; }}
button.lang-tab.active label {{ color: {tab_fg}; }}
textview.editor {{ font-family: monospace; font-size: 10pt; }}
textview.editor text {{ background-color: {panel}; color: {text}; }}
.editor-frame {{ border: 1px solid {input_border}; border-radius: 4px; }}
button.primary {{ background-image: none; background-color: {accent}; border: none; border-radius: 4px;
                  padding: 4px 16px; box-shadow: none; }}
button.primary label {{ color: #ffffff; }}
button.primary:disabled {{ background-color: {disabled}; }}
.note {{ color: {muted}; }}
textview.result {{ font-family: monospace; font-size: 9pt; }}
textview.result text {{ background-color: {result_bg}; color: #eeeeee; }}
textview.result.ok text {{ color: #7ee787; }}
.result-frame {{ background-color: {result_bg}; border-radius: 4px; }}
.menurow {{ background-color: {panel}; border-bottom: 1px solid {border}; }}
menubar {{ background-color: {panel}; border: none; padding: 0; }}
menubar > menuitem {{ color: {text}; padding: 4px 10px; }}
menubar > menuitem:hover {{ background-color: {hover}; }}
menubar > menuitem label {{ color: {text}; }}
button.icon {{ background-image: none; background-color: transparent; border: none; box-shadow: none;
               color: {text}; padding: 0 6px; min-height: 0; min-width: 0; }}
button.icon label {{ color: {text}; font-size: 13pt; }}
button.icon:hover {{ background-color: {hover}; }}
combobox button {{ background-image: none; background-color: {panel}; color: {text};
                   border: 1px solid {input_border}; box-shadow: none; padding: 0 4px; min-height: 0; }}
scrollbar, scrollbar trough {{ background-color: transparent; border: none; }}
scrollbar slider {{ background-color: {input_border}; }}
paned > separator {{ background-color: {border}; background-image: none; min-width: 1px; margin: 0;
                     padding: 0; border: none; }}
.sidebar row {{ margin: 0 8px; }}
button.capsule {{ background-image: none; background-color: transparent; border: 1px solid {accent};
                  border-radius: 999px; padding: 0 14px; margin: 2px 8px; box-shadow: none; min-height: 0; }}
button.capsule label {{ color: {accent}; }}
button.capsule:hover {{ background-color: {active}; }}
button.capsule.on {{ background-color: {accent}; }}
button.capsule.on label {{ color: #ffffff; }}
.sidebar row.locked label {{ color: {muted}; }}
"""


def markdown_widgets(md, palette):
    """Turn the problem markdown into labels and code blocks, like the web page does."""
    widgets = []
    parts = re.split(r"```[a-z]*\n(.*?)```", md, flags=re.S)
    for i, part in enumerate(parts):
        if i % 2:
            label = Gtk.Label(label=part.rstrip("\n"), xalign=0, selectable=True)
            label.get_style_context().add_class("codeblock")
            widgets.append(label)
            continue
        for block in re.split(r"\n\n+", part.strip()):
            if not block:
                continue
            text = GLib.markup_escape_text(block)
            text = re.sub(r"`([^`]+)`", rf'<span font_family="monospace" background="{palette["code_bg"]}"> \1 </span>', text)
            text = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", text)
            if text.startswith("# "):
                text = f'<span size="x-large" weight="bold">{text[2:]}</span>'
            label = Gtk.Label(xalign=0, selectable=True, wrap=True)
            label.set_line_wrap_mode(Pango.WrapMode.WORD_CHAR)
            label.set_markup(text)
            widgets.append(label)
    return widgets


class TrainerWindow(Gtk.Window):
    def __init__(self):
        super().__init__(title="Coding Trainer")
        self.set_default_size(1400, 800)
        self.connect("destroy", Gtk.main_quit)

        self.css = Gtk.CssProvider()
        Gtk.StyleContext.add_provider_for_screen(Gdk.Screen.get_default(), self.css,
                                                 Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION)
        self.desktop = Gio.Settings.new("org.gnome.desktop.interface")
        self.desktop.connect("changed::color-scheme", lambda *a: self.apply_theme())

        self.mode = "course"     # or a capsule track: "capsule" (Proficiency) or "lang" (Lang trainer)
        self.course_pid = None   # course problem to return to when leaving the capsule
        self.module_headers = {} # capsule module number -> header label
        self.current = None      # problem dict from trainer.course_problems or trainer.capsule_problems
        self.code = {}           # lang -> editor text for the current problem
        self.lang = "c"
        self.rows = {}           # problem id -> (row, [dot labels])
        self.syncing = False     # True while menus are set from progress.json, so their handlers stay quiet
        self.accel = Gtk.AccelGroup()
        self.add_accel_group(self.accel)

        outer = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        self.add(outer)
        menurow = Gtk.Box()
        menurow.get_style_context().add_class("menurow")
        menurow.pack_start(self.build_menu(), True, True, 0)
        tips = {"capsule": "150 questions from Hello World to proficient, one set per language",
                "lang": "Fast track to a language's syntax: 40 short drills, all open"}
        self.track_btns = {}
        for track in ("capsule", "lang"):  # packed from the right: Lang trainer ends up left of Proficiency
            btn = Gtk.Button(tooltip_text=tips[track], margin_start=6)
            btn.get_style_context().add_class("capsule")
            btn.connect("clicked", self.on_capsule, track)
            menurow.pack_end(btn, False, False, 0)
            self.track_btns[track] = btn
        outer.add(menurow)
        self.stack = Gtk.Stack(vexpand=True)
        outer.add(self.stack)
        self.stack.add_named(self.build_welcome(), "welcome")
        self.stack.add_named(self.build_main(), "main")
        self.apply_theme()
        self.show_all()
        self.show_screen()

    def show_screen(self):
        """The capsule, or the welcome screen before the course starts, or the course's problem view."""
        progress = trainer.load_progress()
        self.sync_menus(progress)
        self.update_capsule_button(progress or {})
        self.show_mode()
        if self.mode != "course":
            self.load_capsule()
        elif trainer.is_started(progress):
            self.load()
        else:
            self.level_pick.set_active_id("1")
            self.stack.set_visible_child_name("welcome")

    # ---------- menu bar ----------

    def build_menu(self):
        bar = Gtk.MenuBar()

        def menu(label):
            item = Gtk.MenuItem(label=label, use_underline=True)
            sub = Gtk.Menu()
            item.set_submenu(sub)
            bar.append(item)
            return sub

        def radio_group(parent, entries, handler):
            items, group = {}, None
            for key, label in entries:
                item = Gtk.RadioMenuItem.new_with_label_from_widget(group, label)
                group = item
                item.connect("toggled", handler, key)
                parent.append(item)
                items[key] = item
            return items

        course = menu("_Course")
        self.level_item = Gtk.MenuItem(label="Start at level")
        levels = Gtk.Menu()
        self.level_item.set_submenu(levels)
        self.level_items = radio_group(levels, [(n, f"Level {n} · {week['title']}")
                                                for n, (_d, week) in enumerate(trainer.weeks(), 1)], self.on_level_item)
        course.append(self.level_item)
        course.append(Gtk.SeparatorMenuItem())
        reset = Gtk.MenuItem(label="Reset…")
        reset.connect("activate", self.on_reset)
        course.append(reset)

        view = menu("_View")
        self.sidebar_item = Gtk.CheckMenuItem(label="Problem list")
        self.sidebar_item.add_accelerator("activate", self.accel, Gdk.KEY_b, Gdk.ModifierType.CONTROL_MASK,
                                          Gtk.AccelFlags.VISIBLE)
        self.sidebar_item.connect("toggled", self.on_sidebar_item)
        view.append(self.sidebar_item)
        theme = Gtk.MenuItem(label="Theme")
        themes = Gtk.Menu()
        theme.set_submenu(themes)
        self.theme_items = radio_group(themes, [("system", "System"), ("light", "Light"), ("dark", "Dark")],
                                       self.on_theme_item)
        view.append(theme)

        help_menu = menu("_Help")
        about = Gtk.MenuItem(label="About Coding Trainer")
        about.connect("activate", self.on_about)
        help_menu.append(about)
        return bar

    def sync_menus(self, progress):
        """Set menu marks and the sidebar from progress.json without triggering their handlers."""
        settings = progress or {}
        started = trainer.is_started(progress)
        sidebar_open = settings.get("sidebar", "open") == "open"
        self.syncing = True
        self.theme_items[settings.get("theme", "system")].set_active(True)
        if started:
            self.level_items[settings.get("level", 1)].set_active(True)
        self.sidebar_item.set_active(sidebar_open)
        self.syncing = False
        self.level_item.set_sensitive(started)
        self.sidebar_item.set_sensitive(started or self.mode != "course")
        self.show_sidebar(sidebar_open)

    def on_level_item(self, item, level):
        if self.syncing or not item.get_active():
            return
        if self.confirm(self.level_dialog(level)):
            trainer.start_course(level)
            self.mode = "course"
            self.show_screen()
        else:
            self.sync_menus(trainer.load_progress())

    def on_theme_item(self, item, key):
        if self.syncing or not item.get_active():
            return
        trainer.set_setting("theme", key)
        self.apply_theme()

    def on_sidebar_item(self, item):
        if self.syncing:
            return
        trainer.set_setting("sidebar", "open" if item.get_active() else "collapsed")
        self.show_sidebar(item.get_active())

    def toggle_sidebar(self, *_):
        self.sidebar_item.set_active(not self.sidebar_item.get_active())

    def show_sidebar(self, visible):
        self.revealer.set_reveal_child(visible)
        self.show_list_btn.set_visible(not visible)

    # ---------- dialogs ----------

    def dialog(self, kind, title, text, ok_label, destructive=False):
        d = Gtk.MessageDialog(transient_for=self, modal=True, message_type=kind, buttons=Gtk.ButtonsType.NONE,
                              text=title)
        d.format_secondary_text(text)
        d.add_button("Cancel", Gtk.ResponseType.CANCEL)
        ok = d.add_button(ok_label, Gtk.ResponseType.OK)
        if destructive:
            ok.get_style_context().add_class("destructive-action")
        d.set_default_response(Gtk.ResponseType.CANCEL)
        return d

    def confirm(self, d):
        answer = d.run()
        d.destroy()
        return answer == Gtk.ResponseType.OK

    def level_dialog(self, level):
        return self.dialog(Gtk.MessageType.QUESTION, f"Start at level {level}?",
                           f"Level {level} starts today. Levels below {level} will be locked.\n"
                           "Your passed checks and saved code are kept.", f"Start level {level}")

    def reset_dialog(self):
        return self.dialog(Gtk.MessageType.WARNING, "Reset Coding Trainer?",
                           "This permanently deletes:\n"
                           "  • your progress (start date, level, passed checks)\n"
                           "  • ALL your saved code in work/\n"
                           "  • your settings (theme, problem list) and the test cache\n\n"
                           "It cannot be undone.", "Delete everything", destructive=True)

    def on_reset(self, _item):
        if self.confirm(self.reset_dialog()):
            trainer.reset_course()
            self.current = None
            self.apply_theme()
            self.show_screen()

    def on_about(self, _item):
        logo = GdkPixbuf.Pixbuf.new_from_file_at_size(str(trainer.ROOT / "assets" / "coding-trainer.svg"), 96, 96)
        d = Gtk.AboutDialog(transient_for=self, modal=True, program_name="Coding Trainer", version=trainer.VERSION,
                            comments="Daily coding problems in C, C++, Python and Rust",
                            website="https://github.com/shloksatpathy/coding_trainer", logo=logo)
        d.run()
        d.destroy()

    # ---------- layout ----------

    def build_welcome(self):
        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12, valign=Gtk.Align.CENTER,
                      halign=Gtk.Align.CENTER)
        box.get_style_context().add_class("main")
        title = Gtk.Label()
        title.set_markup('<span size="xx-large" weight="bold">Coding Trainer</span>')
        box.add(title)
        box.add(Gtk.Label(label="Weekly problem sets in C, C++, Python and Rust. A new set every 3 days, with the solutions to the previous one."))
        pick = Gtk.Box(spacing=8, halign=Gtk.Align.CENTER)
        pick.add(Gtk.Label(label="Start at level"))
        self.level_pick = Gtk.ComboBoxText()
        for n, (_d, week) in enumerate(trainer.weeks(), 1):
            self.level_pick.append(str(n), f"Level {n} · {week['title']}")
        pick.add(self.level_pick)
        box.add(pick)
        start = Gtk.Button(label="Start today", halign=Gtk.Align.CENTER)
        start.get_style_context().add_class("primary")
        start.connect("clicked", self.on_start)
        box.add(start)
        hint = Gtk.Label()
        hint.set_markup("New to coding? Open <b>◉ Proficiency</b> at the top right: 150 small steps from Hello World, no schedule.")
        box.add(hint)
        hint2 = Gtk.Label()
        hint2.set_markup("Know how to code and need a new language? Open <b>◉ Lang trainer</b>: 40 syntax drills, all open.")
        box.add(hint2)
        return box

    def build_main(self):
        root = Gtk.Box()
        root.get_style_context().add_class("main")

        # Sidebar
        side = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        side.set_size_request(280, -1)
        side.set_hexpand(False)
        side.get_style_context().add_class("sidebar")
        head = Gtk.Box(margin=12, margin_start=6, margin_bottom=6, spacing=4)
        head.add(self.icon_button("☰", "Hide problem list (Ctrl+B)"))
        self.side_title = Gtk.Label(label="Coding Trainer", xalign=0, hexpand=True)
        self.side_title.get_style_context().add_class("app-title")
        head.add(self.side_title)
        side.add(head)
        self.cap_lang_box = Gtk.Box(spacing=8, margin_start=14, margin_bottom=8)
        self.cap_lang_box.add(Gtk.Label(label="Language"))
        self.cap_lang_pick = Gtk.ComboBoxText()
        for lang in trainer.LANGS:
            self.cap_lang_pick.append(lang, NAMES[lang])
        self.cap_lang_pick.connect("changed", self.on_capsule_lang)
        self.cap_lang_box.add(self.cap_lang_pick)
        side.add(self.cap_lang_box)
        self.side_scroll = Gtk.ScrolledWindow(vexpand=True, hscrollbar_policy=Gtk.PolicyType.NEVER)
        self.listbox = Gtk.ListBox()
        self.listbox.connect("row-activated", lambda lb, row: self.open_problem(row.pid))
        self.side_scroll.add(self.listbox)
        side.add(self.side_scroll)
        self.revealer = Gtk.Revealer(transition_type=Gtk.RevealerTransitionType.SLIDE_RIGHT, transition_duration=150)
        self.revealer.add(side)
        root.add(self.revealer)

        paned = Gtk.Paned(hexpand=True)
        paned.set_position(500)

        # Statement
        scroll = Gtk.ScrolledWindow(hscrollbar_policy=Gtk.PolicyType.NEVER)
        scroll.get_style_context().add_class("statement")
        self.statement = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10, margin=24, margin_top=20)
        scroll.add(self.statement)
        column = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        column.get_style_context().add_class("statement")
        self.show_list_btn = self.icon_button("☰", "Show problem list (Ctrl+B)")
        self.show_list_btn.set_halign(Gtk.Align.START)
        self.show_list_btn.set_margin_start(6)
        self.show_list_btn.set_margin_top(8)
        self.show_list_btn.set_no_show_all(True)
        column.add(self.show_list_btn)
        scroll.set_vexpand(True)
        column.add(scroll)
        paned.pack1(column, resize=True, shrink=False)

        # Editor pane
        editor = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8, margin=12)
        wrap = Gtk.Box()
        wrap.get_style_context().add_class("editor-pane")
        wrap.pack_start(editor, True, True, 0)

        tabs = Gtk.Box(spacing=4)
        self.tab_buttons = {}
        for lang in trainer.LANGS:
            b = Gtk.Button(label=NAMES[lang])
            b.get_style_context().add_class("lang-tab")
            b.connect("clicked", lambda _b, l=lang: self.select_lang(l))
            self.tab_buttons[lang] = b
            tabs.add(b)
        editor.add(tabs)

        frame = Gtk.ScrolledWindow(vexpand=True)
        frame.get_style_context().add_class("editor-frame")
        self.editor = Gtk.TextView(monospace=True, left_margin=10, right_margin=10, top_margin=10,
                                   bottom_margin=10)
        self.editor.get_style_context().add_class("editor")
        self.editor.connect("key-press-event", self.on_editor_key)
        frame.add(self.editor)
        editor.add(frame)

        actions = Gtk.Box(spacing=8)
        self.check_btn = Gtk.Button(label="Check")
        self.check_btn.get_style_context().add_class("primary")
        self.check_btn.connect("clicked", self.on_check)
        self.solution_btn = Gtk.Button(label="Reference solution")
        self.solution_btn.get_style_context().add_class("primary")
        self.solution_btn.connect("clicked", self.on_solution)
        self.hint_btn = Gtk.Button(label="Hint")
        self.hint_btn.get_style_context().add_class("primary")
        self.hint_btn.connect("clicked", self.on_hint)
        self.next_btn = Gtk.Button(label="Next →", no_show_all=True)
        self.next_btn.get_style_context().add_class("primary")
        self.next_btn.connect("clicked", lambda _b: self.open_problem(self.current["next"]))
        self.solution_note = Gtk.Label()
        self.solution_note.get_style_context().add_class("note")
        actions.add(self.check_btn)
        actions.add(self.solution_btn)
        actions.add(self.hint_btn)
        actions.add(self.next_btn)
        actions.add(self.solution_note)
        self.set_hints([])
        editor.add(actions)

        out = Gtk.ScrolledWindow()
        out.set_size_request(-1, 220)
        out.get_style_context().add_class("result-frame")
        self.result = Gtk.TextView(editable=False, cursor_visible=False, monospace=True, wrap_mode=Gtk.WrapMode.WORD_CHAR,
                                   left_margin=10, right_margin=10, top_margin=10, bottom_margin=10)
        self.result.get_style_context().add_class("result")
        out.add(self.result)
        editor.add(out)

        paned.pack2(wrap, resize=True, shrink=False)
        root.add(paned)
        return root

    def icon_button(self, text, tooltip):
        b = Gtk.Button(label=text, tooltip_text=tooltip)
        b.get_style_context().add_class("icon")
        b.connect("clicked", self.toggle_sidebar)
        return b

    # ---------- theme ----------

    def theme_choice(self):
        progress = trainer.load_progress()
        return progress.get("theme", "system") if progress else "system"

    def apply_theme(self):
        choice = self.theme_choice()
        dark = choice == "dark" or (choice == "system" and self.desktop.get_string("color-scheme") == "prefer-dark")
        self.palette = PALETTES["dark" if dark else "light"]
        Gtk.Settings.get_default().set_property("gtk-application-prefer-dark-theme", dark)
        self.css.load_from_data(CSS.format(**self.palette).encode())
        if self.current:
            self.render_statement()

    # ---------- data ----------

    def on_start(self, _button):
        trainer.start_course(int(self.level_pick.get_active_id()))
        self.show_screen()

    def clear_list(self):
        for child in self.listbox.get_children():
            self.listbox.remove(child)
        self.rows = {}
        self.current = None

    def show_mode(self):
        """Sidebar title, language picker, tabs and Next button for the course or the capsule."""
        capsule = self.mode != "course"
        self.side_title.set_text(trainer.TRACKS[self.mode]["title"] if capsule else "Coding Trainer")
        self.cap_lang_box.set_visible(capsule)
        self.next_btn.set_visible(capsule)
        for lang, b in self.tab_buttons.items():
            b.set_visible(not capsule or lang == self.lang)
        for track, btn in self.track_btns.items():
            ctx = btn.get_style_context()
            if track == self.mode:
                ctx.add_class("on")
            else:
                ctx.remove_class("on")

    def load(self):
        progress = trainer.load_progress()
        self.clear_list()
        today = datetime.date.today()
        self.problems = [p for p in trainer.course_problems(progress) if p["unlock"] <= today]
        last_set = None
        current_header = None
        for p in self.problems:
            if (p["week"], p["set"]) != last_set:
                last_set = (p["week"], p["set"])
                is_current = today < p["solution_unlock"]
                header = Gtk.ListBoxRow(selectable=False, activatable=False)
                box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, margin_top=10)
                label = Gtk.Label(xalign=0, label=f"W{p['week']} · L{p['level']} · SET {p['set']} · {p['unlock']}"
                                  + (" · CURRENT" if is_current else ""))
                label.get_style_context().add_class("set-header")
                if is_current:
                    label.get_style_context().add_class("current")
                    current_header = header
                title = Gtk.Label(xalign=0, label=p["set_title"])
                title.get_style_context().add_class("set-title")
                box.add(label)
                box.add(title)
                header.add(box)
                self.listbox.add(header)
            row = Gtk.ListBoxRow()
            row.pid = p["id"]
            row.get_style_context().add_class("prob")
            box = Gtk.Box(margin=4, margin_start=6, margin_end=6)
            box.pack_start(Gtk.Label(label=f"{p['id'].upper()} {p['name'][4:].replace('_', ' ')}", xalign=0,
                                     ellipsize=Pango.EllipsizeMode.END), True, True, 0)
            dots = []
            for lang in trainer.LANGS:
                dot = Gtk.Label(label="●", tooltip_text=NAMES[lang])
                dot.get_style_context().add_class("dot")
                box.pack_start(dot, False, False, 1)
                dots.append(dot)
            row.add(box)
            self.listbox.add(row)
            self.rows[p["id"]] = (row, dots)
        self.update_dots(progress)
        self.listbox.show_all()
        self.stack.set_visible_child_name("main")
        last = self.problems[-1]
        if self.course_pid in self.rows:
            self.open_problem(self.course_pid)
            GLib.idle_add(self.scroll_to, self.rows[self.course_pid][0])
            return
        self.open_problem(next(p["id"] for p in self.problems if (p["week"], p["set"]) == (last["week"], last["set"])))
        GLib.idle_add(self.scroll_to, current_header or self.rows[last["id"]][0])

    def scroll_to(self, row):
        alloc = row.get_allocation()
        self.side_scroll.get_vadjustment().set_value(alloc.y)

    def update_dots(self, progress):
        for pid, (_row, dots) in self.rows.items():
            passed = progress["passed"].get(pid, {})
            for lang, dot in zip(trainer.LANGS, dots):
                ctx = dot.get_style_context()
                if lang in passed:
                    ctx.add_class("ok")
                else:
                    ctx.remove_class("ok")

    # ---------- problem view ----------

    def open_problem(self, pid):
        self.current = next(p for p in self.problems if p["id"] == pid)
        self.listbox.select_row(self.rows[pid][0])
        self.code = {}
        for lang in [self.lang] if self.mode != "course" else trainer.LANGS:
            f = self.current["work"] / f"main.{lang}"
            self.code[lang] = f.read_text() if f.exists() else trainer.STUBS[lang]
        self.render_statement()
        self.set_result("", False)
        if self.mode != "course":
            self.capsule_buttons(trainer.load_progress() or {})
        else:
            unlocked = datetime.date.today() >= self.current["solution_unlock"]
            self.solution_btn.set_sensitive(unlocked)
            self.solution_note.set_text("" if unlocked else f"Solution unlocks {self.current['solution_unlock']}")
        self.set_hints([])
        self.editor.get_buffer().set_text(self.code[self.lang])
        self.mark_tab()

    def render_statement(self):
        for child in self.statement.get_children():
            self.statement.remove(child)
        if self.mode != "course":
            md = trainer.capsule_statement(self.current, self.lang)
        else:
            md = (self.current["dir"] / "problem.md").read_text()
        for w in markdown_widgets(md, self.palette):
            self.statement.add(w)
        self.statement.show_all()

    def editor_text(self):
        buf = self.editor.get_buffer()
        return buf.get_text(buf.get_start_iter(), buf.get_end_iter(), True)

    def select_lang(self, lang):
        self.code[self.lang] = self.editor_text()
        self.lang = lang
        self.editor.get_buffer().set_text(self.code[lang])
        self.mark_tab()
        self.set_hints([])

    def mark_tab(self):
        for lang, b in self.tab_buttons.items():
            ctx = b.get_style_context()
            if lang == self.lang:
                ctx.add_class("active")
            else:
                ctx.remove_class("active")

    def on_editor_key(self, _view, event):
        if event.keyval == Gdk.KEY_Tab:
            self.editor.get_buffer().insert_at_cursor("    ")
            return True
        return False

    def set_result(self, text, ok):
        self.result.get_buffer().set_text(text)
        ctx = self.result.get_style_context()
        if ok:
            ctx.add_class("ok")
        else:
            ctx.remove_class("ok")

    # ---------- actions ----------

    def on_check(self, _button):
        p, lang = self.current, self.lang
        self.code[lang] = self.editor_text()
        p["work"].mkdir(parents=True, exist_ok=True)
        (p["work"] / f"main.{lang}").write_text(self.code[lang])
        (p["work"] / "in.txt").write_text((p["dir"] / "tests" / "1.in").read_text())
        self.check_btn.set_sensitive(False)
        self.set_result(f"Checking {NAMES[lang]}...", False)
        self.set_hints([])

        def work():
            if "prev" in p:  # a capsule question: the check also records the attempt and a pass
                ok, report, failure = trainer.capsule_check(trainer.load_progress() or {}, p, lang)
            else:
                ok, report, failure = trainer.check_lang(p, lang)
            GLib.idle_add(self.check_done, p, lang, ok, report, failure)

        threading.Thread(target=work, daemon=True).start()

    def check_done(self, p, lang, ok, report, failure):
        progress = trainer.load_progress()
        if "prev" in p:
            self.update_capsule_button(progress)
            if self.current is p:
                self.update_capsule_marks(progress)
                self.capsule_buttons(progress)
        else:
            if ok:
                trainer.record_pass(progress, p, lang)
            if self.mode == "course":
                self.update_dots(progress)
        if self.current is p and self.lang == lang:
            self.set_result(report, ok)
            self.set_hints(trainer.hints(p, failure))
        self.check_btn.set_sensitive(True)

    def on_solution(self, _button):
        if self.mode != "course":
            solution = trainer.capsule_solution(trainer.load_progress(), self.current, self.lang)
            self.set_result(f"# Reference solution ({NAMES[self.lang]})\n\n" + solution, False)
        else:
            solution = (self.current["dir"] / "solution.py").read_text()
            self.set_result("# Reference solution (Python)\n\n" + solution, False)
        self.set_hints([])

    def set_hints(self, hints, shown=0):
        """Hints for the last failed check; they are only shown one at a time on click."""
        self.hints, self.shown = hints, shown
        self.hint_btn.set_label(f"Hint {shown}/{len(hints)}" if hints else "Hint")
        self.hint_btn.set_sensitive(shown < len(hints))

    def on_hint(self, _button):
        buf = self.result.get_buffer()
        k = self.shown + 1
        buf.insert(buf.get_end_iter(), f"\n\n── Hint {k}/{len(self.hints)} ──\n{self.hints[k - 1]}")
        buf.place_cursor(buf.get_end_iter())
        self.result.scroll_to_mark(buf.get_insert(), 0, False, 0, 0)
        self.set_hints(self.hints, k)

    # ---------- proficiency capsule ----------

    def update_capsule_button(self, progress):
        for track, btn in self.track_btns.items():
            lang = trainer.capsule(progress, track)["lang"]
            total = len(trainer.capsule_problems(lang, track))
            btn.set_label(f"◉ {trainer.TRACKS[track]['title']} · {NAMES[lang]}  {len(trainer.capsule_passed(progress, lang, track))}/{total}")

    def on_capsule(self, _button, track):
        if self.mode == "course":
            self.course_pid = self.current["id"] if self.current else None
        self.mode = "course" if self.mode == track else track
        self.show_screen()

    def on_capsule_lang(self, combo):
        if self.syncing:
            return
        progress = trainer.load_progress() or {}
        trainer.capsule(progress, self.mode)["lang"] = combo.get_active_id()
        trainer.save_progress(progress)
        self.show_screen()

    def load_capsule(self):
        progress = trainer.load_progress() or {}
        self.lang = trainer.capsule(progress, self.mode)["lang"]
        self.clear_list()
        self.show_mode()
        self.syncing = True
        self.cap_lang_pick.set_active_id(self.lang)
        self.syncing = False
        self.problems = trainer.capsule_problems(self.lang, self.mode)
        self.module_headers = {}
        for p in self.problems:
            if p["module"] not in self.module_headers:
                header = Gtk.ListBoxRow(selectable=False, activatable=False)
                box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, margin_top=10)
                label = Gtk.Label(xalign=0)
                label.get_style_context().add_class("set-header")
                title = Gtk.Label(xalign=0, label=p["module_title"])
                title.get_style_context().add_class("set-title")
                box.add(label)
                box.add(title)
                header.add(box)
                self.listbox.add(header)
                self.module_headers[p["module"]] = label
            row = Gtk.ListBoxRow()
            row.pid = p["id"]
            row.get_style_context().add_class("prob")
            box = Gtk.Box(margin=4, margin_start=6, margin_end=6)
            box.pack_start(Gtk.Label(label=f"{p['id'].upper()} {p['title'].replace('_', ' ')}{' ★' if p['important'] else ''}", xalign=0,
                                     ellipsize=Pango.EllipsizeMode.END), True, True, 0)
            mark = Gtk.Label()
            box.pack_start(mark, False, False, 1)
            row.add(box)
            self.listbox.add(row)
            self.rows[p["id"]] = (row, [mark])
        self.update_capsule_marks(progress)
        self.listbox.show_all()
        self.stack.set_visible_child_name("main")
        passed = trainer.capsule_passed(progress, self.lang, self.mode)
        first = next((p["id"] for p in self.problems if p["id"] not in passed), self.problems[-1]["id"])
        self.open_problem(first)
        GLib.idle_add(self.scroll_to, self.rows[first][0])

    def update_capsule_marks(self, progress):
        """✓ passed, ▶ open, 🔒 locked; locked questions can't be opened."""
        passed = trainer.capsule_passed(progress, self.lang, self.mode)
        for p in self.problems:
            row, (mark,) = self.rows[p["id"]]
            is_open = trainer.capsule_open(progress, p, self.lang)
            mark.set_text("✓" if p["id"] in passed else "▶" if is_open else "🔒")
            row.set_activatable(is_open)
            row.set_selectable(is_open)
            if is_open:
                row.get_style_context().remove_class("locked")
            else:
                row.get_style_context().add_class("locked")
        for m, label in self.module_headers.items():
            questions = [p for p in self.problems if p["module"] == m]
            label.set_text(f"MODULE {m} · {sum(p['id'] in passed for p in questions)}/{len(questions)}")

    def capsule_buttons(self, progress):
        attempted = trainer.capsule_attempted(progress, self.current, self.lang)
        self.solution_btn.set_sensitive(attempted)
        self.solution_note.set_text("" if attempted else "Check once to unlock the solution")
        self.next_btn.set_sensitive(self.current["id"] in trainer.capsule_passed(progress, self.lang, self.mode)
                                    and self.current["next"] is not None)


if __name__ == "__main__":
    # Matches StartupWMClass in the launcher written by scripts/install-desktop.sh, so the dock groups the window.
    Gdk.set_program_class("coding-trainer")
    GLib.set_application_name("Coding Trainer")
    Gtk.Window.set_default_icon_from_file(str(trainer.ROOT / "assets" / "coding-trainer.svg"))
    TrainerWindow()
    Gtk.main()
