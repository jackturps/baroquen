# baroquen

baroquen is a tool for compiling a static website from a directory of markdown files.

Install the dependencies (python and pandoc) with the script at:
```
./baroquen/deps/<your OS>
```

Run with:
```
python3 ./baroquen/baroquen.py -u <site URL> -s <markdown source directory> -t <custom HTML template>
```

For example:
```
python3 baroquen/baroquen.py -u https://jackturps.com -s src -t src/template.html
```

This will output a static HTML site to `./build`, which can then be hosted (by cloudflare, github, etc).

The HTML template can be omitted in favour of a default template, but its ugly!
