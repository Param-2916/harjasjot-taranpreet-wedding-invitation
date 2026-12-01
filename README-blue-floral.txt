BLUE FLORAL INVITATION
Open index.html (or blue-floral-invitation.html) in a browser. The index page opens the invitation.

Files:
  blue-floral-invitation.html
  assets/blue-floral-plain.jpg          (image 1, background)
  assets/blue-floral-couple.jpg         (image 2, full reference)
  assets/blue-floral-couple-cutout.png  (couple + mandap lifted from image 2, used on the cover)
  assets/monogram-gold.png              (optional custom monogram)
  assets/music.mp3                      (optional; plays only after OPEN INVITATION is clicked)
  tools/make_monogram.py

GitHub Pages deployment instructions are in README.md. The included GitHub Actions workflow deploys the static site from the main branch.

Optional monogram:
  python3 -m pip install pillow numpy
  python3 tools/make_monogram.py your-original-monogram.png assets/monogram-gold.png

Until assets/monogram-gold.png exists, the page shows small gold diamonds instead.
