
# 🛡️ RepoGuard

A lightweight, open-source repository health checker built with Python.

## Features

- Detect possible hardcoded API keys and passwords.
- Identify Python syntax errors.
- Check for missing documentation.
- Run locally without external dependencies.
- Report potential secrets without exposing their values.

## Installation

Requires Python 3.8 or newer.

    git clone https://github.com/officialroshanborse/RepoGuard.git
    cd RepoGuard

## Usage

    python repoguard.py .

## Project Status

Version 0.1.0 - Early Development

## Roadmap

- Automated testing
- JSON report generation
- Custom scanning rules
- GitHub Actions integration

## Limitations

Secret detection is heuristic and may miss some
secrets or produce false positives.

This tool is not a complete security audit.

## Contributing

Contributions, bug reports, and feature requests
are welcome.

## License

MIT License.
