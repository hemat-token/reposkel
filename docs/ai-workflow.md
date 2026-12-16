# AI workflow

reposkel splits the job in two: the tool produces everything that is the same for every
project, and the AI writes only what is specific to yours.

## 1. Generate

```bash
reposkel init "My Tool" --type python --author "Your Name" --description "One line." --owner you
```

## 2. Hand over

Give the AI model exactly two inputs:

1. `.reposkel/BRIEF.md`: six rules, about 150 words.
2. The output of `reposkel todo`, one line per task, for example:

```text
README.md:11  List 3-6 user-facing features, one line each. Only features that exist in the code.
pyproject.toml:19  Add a [project.urls] table (Homepage, Issues, Changelog) once the repository URL is known.
```

The AI does not need the whole tree in its context. It opens only the listed files and lines.

## 3. Marker format

A marker is a comment containing `TODO(AI):` followed by one instruction, in any comment style:

```markdown
<!-- TODO(AI): List 3-6 user-facing features, one line each. -->
```

```python
# TODO(AI): Replace this line with a minimal, runnable example (max 15 lines).
```

```kotlin
compileSdk = 0 // TODO(AI): set to the current stable compile SDK (integer)
```

The AI replaces the marker with real content and removes it.

## 4. Verify

```bash
reposkel check
```

Errors (exit code 1): unfilled markers, unresolved `@@variables@@`, angle-bracket placeholders,
missing README / LICENSE / `.gitignore`, a Gradle project without `gradlew`, committed secrets,
and forbidden files such as `.env` or keystores. Secret findings never print the secret itself.

When git is available, only files git would commit are scanned, so ignored files are skipped.

## 5. Finish

```bash
reposkel finish
```

Runs the checks again and, if clean, deletes `.reposkel/`.

## Ignoring example content

Projects that legitimately mention markers in documentation (like this one) list those paths
in a `.reposkelignore` file, one glob per line. Secret and forbidden-file checks are never ignored.
