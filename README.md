# zmachine

Z-machine interactive fiction library for Emacs, using Frotz.

Story files are discovered in configurable directories and identified using Babel's implementation of the Treaty of Babel. Bibliographic metadata is read from a local iFiction catalogue and presented through Emacs completion or an interactive, sortable game catalogue.

Both interfaces use a shared game inventory containing titles, authors, publication dates, series information, descriptions, IFIDs, and actual Z-machine versions.

Game selection uses bibliographic title sorting, ignoring leading articles. The game catalogue groups works by directory, placing series before standalone titles and ordering series entries by their recorded sequence numbers. Blank rows separate directories and series from standalone works.

Series-aware sorting is enabled by default and may be disabled through `zmachine-sort-series`, reverting to bibliographic title sorting within each directory.

Missing bibliographic records can be retrieved from the Interactive Fiction Database (IFDB) and merged into the local catalogue using an external Python script.

Bibliographic descriptions are formatted for display, decoding common HTML entities, removing source indentation, and preserving paragraph boundaries. The source metadata is left unchanged.

Frotz runs in an Emacs terminal buffer, which is automatically closed when the interpreter exits. Saved games use the Quetzal format and are stored in per-game directories, optionally shared through iCloud Drive with Frotz on iPadOS.

## Requirements
- `Frotz`, for playing games
- `Babel`, for identifying story files
- `Python 3`, for catalogue maintenance
- `merge-ifiction.py`, for merging iFiction records

## Commands
- `zmachine` --- Select and play a game.
- `zmachine-list-games` --- Browse the game catalogue.
- `zmachine-update-catalogue` --- Retrieve missing metadata.

## Game catalogue
- `RET` --- Play the selected game.
- `i` --- Display bibliographic information.
- `f` --- Open the story directory in Dired.
- `g` --- Refresh the catalogue.
- `q` --- Close the catalogue.

## Running games
`C-c C-q` --- Terminate Frotz and close the game buffer.

## Configuration
- `zmachine-directory` --- Base directory for game metadata.
- `zmachine-directories` --- Directories containing story files.
- `zmachine-catalogue` --- Local iFiction catalogue.
- `zmachine-save-directory` --- Directory for Quetzal saves.
- `zmachine-sort-series` --- Enable series-aware catalogue sorting (default: `t`).

`ZCODE_PATH` is synchronized with `zmachine-directories` through the customization setter.

## Installation

`zmachine.el` should be placed in your Emacs load-path.

It can be loaded with `(require 'zmachine)`, or:

```elisp
(use-package zmachine
:ensure nil
:commands (zmachine
zmachine-list-games
zmachine-update-catalogue)
:bind ("C-c g" . zmachine-list-games)
:custom
(zmachine-directories '("~/Documents/Games/Infocom"))
```

### Babel

Z-Machine uses the Treaty of Babel command-line utility to identify interactive-fiction story files by IFID.

Source code and compilation instructions:

https://github.com/iftechfoundation/babel-tool

Compile Babel for your platform and place the `babel` executable somewhere in your PATH.

The optional `babel-get` utility is not required.

### Python

Python 3 is required only for catalogue updates. The included `merge-ifiction.py` script combines retrieved iFiction records with the local catalogue.


### Supporting files

The distribution includes two supporting files:

- `merge-ifiction.py` --- Python script for merging bibliographic records.
- `babel.ifiction` --- Initial iFiction metadata catalogue.

By default, `zmachine-directory` is `~/Documents/Games`.

Copy both files there:

```sh
mkdir -p ~/Documents/Games
cp babel.ifiction merge-ifiction.py ~/Documents/Games/
```

Story files may be stored in separate directories, specified through `zmachine-directories`.

The location of the metadata catalogue can be changed through `zmachine-catalogue`. The Python script is located using `zmachine-directory`.

Python 3 is required only when updating the catalogue using `M-x zmachine-update-catalogue`.

## Getting started

Run `M-x zmachine-list-games` to browse the catalogue.

Press `RET` to play a selected game, or `i` to display its bibliographic information.

Alternatively, run `M-x zmachine` to select a story through Emacs completion.

Run `M-x zmachine-update-catalogue` to retrieve missing bibliographic records from IFDB.
