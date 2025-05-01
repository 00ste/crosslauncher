# Crosslauncher

A minimal, configurable, cross-platform application launcher and bookmark manager.

![](screenshot-1.png "The application")

## Dependencies

```python
pip install PySide6 pyzmq
```

## Usage

```python
python3 cl_single_instance_application.py
```

## Configuration

The launcher is configured by one or more `csv` files, which have no header, use `;` as a separator, and contain four columns:

1. `name`: The name of the item.
2. `tags`: A comma-separated list of tags.
3. `args`: The arguments of the item, which depend based on the `type` field. 
    - If `type` is `clipboard`, the field `args` will be placed inside the clipboard.
    - If `type` is `application`, the field `args` will be executed as a shell script.
4. `type`: The type of item, either `application` or `clipboard`.

The separator character and file path of the directory that contains the `csv` files can be edited inside the file `cl_main_window.py`