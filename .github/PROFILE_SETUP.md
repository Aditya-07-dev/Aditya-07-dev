# Publish the Arctic Blue profile

Upload **README.md and the entire assets folder together** into the root of your public **Aditya-07-dev** repository. The graphics will be missing if you only paste the README.

## Quick setup

1. Extract `Aditya-07-dev-profile.zip` into any empty folder. The archive contains the complete profile and editable source at its root. Read `START-HERE.txt` for a quick walkthrough.
2. Sign in to GitHub as **Aditya-07-dev** and open your public profile repository named **Aditya-07-dev**. Create it if it does not exist.
3. Upload `README.md` and the `assets` folder to the repository root. Preserve the filenames and folder structure.
4. Commit the changes, then visit your profile.

You may also upload `.github` to preserve the setup notes and graphics source. No build command, token, workflow or deployment is needed to display the profile.

GitHub's [profile README documentation](https://docs.github.com/en/account-and-profile/how-tos/profile-customization/managing-your-profile-readme) describes the repository naming and visibility requirements.

## Preview

Open `preview.html` in a browser with `assets` beside it. It previews the same HTML used by the README with a GitHub-inspired dark background. GitHub controls its actual surrounding page theme and spacing.

The exact opening GIF is loaded directly from the URL you supplied and is the first visual, above the linked name heading. It is 800 pixels wide on desktop and shrinks on narrow screens. The cover remains hidden to match your supplied README. Preview images need an internet connection for the GIF, skill icons and live cards.

## What is included

- A bold Space Grotesk name heading with an ice-blue-to-cyan fill linked to your Linktree, plus the optional unused cover
- Twenty-two SVG assets including centered title panels, diagrams, social tiles, buttons and the name heading
- Eight app logos embedded directly in the social cards
- Stacked top buttons and matching project buttons placed side by side
- A typing animation and technology icon rows
- GitHub stats, language distribution, contribution streak and activity graph
- Your qualifications, skills, CampusCare individual project, project experience and eight social profiles

Visible authored text contains no slash or closing parenthesis characters. Slashes remain in HTML markup and image URLs because they are required for the README to render correctly.

## Editing

Edit `.github/build_profile.py` and run `python .github/build_profile.py` to regenerate the README, SVG panels and preview. Keep `.github/brand-icons` and `.github/fonts` alongside the script because they contain the logo paths and name outlines. This uses only Python's standard library and leaves the generated PNG cover intact. Running it overwrites manual changes to those generated files. The displayed README needs only `README.md` and `assets`.

To change the name lettering, edit `.github/build_name.py`, install `.github/requirements-font.txt`, run `python .github/build_name.py`, then rebuild the profile. The font and its license are bundled. The finished heading uses vector paths, so no font installation is required to view it.

The cover prompt and inspiration sources are recorded in `DESIGN_NOTES.md` in this folder.

## Content and data

CampusCare is described as an individual academic project following your latest correction. This supersedes the team attribution in the original project document. No employment, internship history or certifications were invented. The potentially outdated academic year, student roll numbers and unrelated personal material were omitted.

Live cards use public GitHub data. Language percentages reflect repository content, not proficiency. Hosted services may be cached, rate-limited or temporarily unavailable.

The project description is based on the supplied documents. It is not an independent security audit.
