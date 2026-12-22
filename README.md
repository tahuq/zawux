# zawux

Mailbox archive splitter tool: zawux cuts a giant mbox export into individual messages or yearly files that mail programs can actually open.

## The problem

An account export arrives as one 14 GB file. Your client stalls on import, your editor refuses, and a plain `csplit` on lines starting with `From ` cuts messages in half, because that phrase also appears at the start of ordinary sentences in message bodies.

## How it finds boundaries

A separator is accepted only when the line begins with `From `, follows a blank line and is immediately followed by something that parses as a header field. Quoted `>From` lines are restored to their original form unless you pass `--keep-quoting`.

## Usage

```sh
zawux split takeout.mbox -o mail/ --by year
zawux split takeout.mbox -o eml/ --by message
zawux stats takeout.mbox
```

The last command gives a quick overview:

```
messages        81,377
largest         48 MB  "Re: final video files"
attachments     9.6 GB of 14.1 GB
duplicate ids   2,904
unparsed        3
```

## Installing

```sh
python -m pip install ./zawux
```

The package relies on the `email` module from the standard library and reads the input as a stream, so memory use follows the size of the biggest single message.

## Options

- `--dedupe` keeps one copy per Message-ID, preferring the longest.
- `--strip-attachments 5M` replaces large parts with a note naming the file, type and size.
- `--save-attachments files/` writes them out, with names sanitised so that a hostile `../../` cannot escape the folder.
- `--from alice@corp.internal` keeps only matching senders.
- `--resume` continues an interrupted run from the last complete message.

## Names on disk

Per message output is called `000123_subject-words.eml`. The counter keeps order stable and the subject is trimmed to sixty characters of safe text. Messages with no subject are named `untitled`.

## Return codes

0 when every message was written, 1 when some were set aside in `unparsed.mbox`, 2 when the input does not look like mbox at all.

## Things to know

The original file is opened read only. Character sets declared wrongly by the sender are passed through as they are, since guessing would change what you are archiving. Folder or label information survives only if the exporter wrote it into a header. Keep the source file until you have opened a sample of the output in the program you plan to use.

## Checking the result

After a split, run `zawux verify takeout.mbox mail/`. It counts messages on both sides and compares a digest of each body, so you learn about anything lost before deleting the export. Messages removed by `--dedupe` are accounted for separately and listed with the identifier that caused them to be treated as copies, in case two different mails share one by mistake.

Very large exports are best processed on a local disk. Writing eighty thousand small files to a network share can take longer than parsing the whole archive, and `--by year` avoids that cost entirely.
