# AirBnB Clone - The Console

This project is the first step toward building a full AirBnB clone web application. It implements a command-line interpreter (`console.py`) to manage AirBnB objects (`BaseModel`, `User`, `State`, `City`, `Amenity`, `Place`, and `Review`) backed by JSON file serialization (`FileStorage`).

## Features

- Object lifecycle management: create, show, update, list (`all`), and destroy instances.
- Serialization and deserialization pipeline:
  `Instance <-> Dictionary <-> JSON string <-> file.json`
- Modular package structure (`models/` and `models/engine/`) with unit tests (`tests/`).

## Command Interpreter

### How to Start It

Interactive mode:
```bash
./console.py
```

Non-interactive mode:
```bash
echo "help" | ./console.py
```

### How to Use It

Available commands inside `(hbnb)`:

| Command | Description | Usage |
| :--- | :--- | :--- |
| `quit` | Exit the console | `quit` |
| `EOF` | Exit the console (`Ctrl+D`) | `EOF` |
| `help` | Show available commands or help for a command | `help [command]` |
| `create` | Create a new instance and print its `id` | `create <class name>` |
| `show` | Print the string representation of an instance | `show <class name> <id>` |
| `destroy` | Delete an instance and save changes | `destroy <class name> <id>` |
| `all` | Print all instances or all instances of a class | `all [class name]` |
| `update` | Update an attribute of an instance | `update <class name> <id> <attribute> "<value>"` |

### Examples

```text
$ ./console.py
(hbnb) create BaseModel
49faff9a-6318-451f-87b6-910505c55907
(hbnb) show BaseModel 49faff9a-6318-451f-87b6-910505c55907
[BaseModel] (49faff9a-6318-451f-87b6-910505c55907) {'id': '49faff9a-6318-451f-87b6-910505c55907', 'created_at': datetime.datetime(...), 'updated_at': datetime.datetime(...)}
(hbnb) update BaseModel 49faff9a-6318-451f-87b6-910505c55907 first_name "Betty"
(hbnb) all BaseModel
["[BaseModel] (49faff9a-6318-451f-87b6-910505c55907) {'id': '49faff9a-6318-451f-87b6-910505c55907', 'created_at': datetime.datetime(...), 'updated_at': datetime.datetime(...), 'first_name': 'Betty'}"]
(hbnb) destroy BaseModel 49faff9a-6318-451f-87b6-910505c55907
(hbnb) quit
$
```

## Running Tests

```bash
python3 -m unittest discover tests
```
