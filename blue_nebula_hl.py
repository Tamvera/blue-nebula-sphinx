from pygments.style import Style
from pygments.token import (
    Comment, Error, Generic, Keyword, Literal, Name, Number,
    Operator, Other, Punctuation, String, Text, Token, Whitespace,
)


class BlueNebulaStyle(Style):
    """Neon-blue / dark-bg syntax highlight palette."""

    name = "blue_nebula"
    background_color = "#0d1117"
    highlight_color = "#1c2436"
    line_number_color = "#4e6080"

    styles = {
        Token:              "#d0dff5",
        Whitespace:         "",
        Error:              "bg:#ff4d6a #fff",

        Comment:            "italic #4e6080",
        Comment.Multiline:  "italic #4e6080",
        Comment.Single:     "italic #4e6080",

        Keyword:            "bold #00aaff",
        Keyword.Constant:   "#7b5ea7",
        Keyword.Declaration:"bold #00aaff",
        Keyword.Namespace:  "#00aaff",
        Keyword.Type:       "#66d9ff",

        Name:               "#d0dff5",
        Name.Attribute:     "#00e5a0",
        Name.Builtin:       "#a78bfa",
        Name.Class:         "bold #66d9ff",
        Name.Constant:      "#f0c040",
        Name.Decorator:     "#00b07a",
        Name.Entity:        "#f0c040",
        Name.Exception:     "bold #ff4d6a",
        Name.Function:      "#66d9ff",
        Name.Label:         "#8899b5",
        Name.Namespace:     "#00aaff",
        Name.Other:         "#d0dff5",
        Name.Tag:           "#00aaff",
        Name.Variable:      "#d0dff5",

        Number:             "#f0c040",
        Number.Float:       "#f0c040",
        Number.Hex:         "#f0a000",
        Number.Integer:     "#f0c040",

        Operator:           "#0077cc",
        Operator.Word:      "bold #00aaff",

        Punctuation:        "#8899b5",

        String:             "#00e5a0",
        String.Doc:         "italic #4e6080",
        String.Escape:      "#ff4d6a",
        String.Interpol:    "#33bbff",
        String.Other:       "#00e5a0",
        String.Regex:       "#f0c040",
        String.Single:      "#00e5a0",
        String.Symbol:      "#a78bfa",

        Generic.Deleted:    "bg:#3a1020 #ff4d6a",
        Generic.Emph:       "italic",
        Generic.Error:      "#ff4d6a",
        Generic.Heading:    "bold #00aaff",
        Generic.Inserted:   "bg:#0a2515 #00e5a0",
        Generic.Output:     "#8899b5",
        Generic.Prompt:     "bold #4e6080",
        Generic.Strong:     "bold",
        Generic.Subheading: "bold #00e5a0",
        Generic.Traceback:  "#ff4d6a",
    }
