# Screen catalogue (41 screens, desktop + phone)

Frame names follow `<Area> / <code> · <name> · desktop|phone`. Desktop frames are 1440 x 900, phone frames 390 x 844 (some phone screens are taller: 860-1091).

| Code | Screen | Shown when the user… | Notes |
|---|---|---|---|
| A1 | Pick your vibe | finished loading the app for the first time | three style cards, step 1 of 3 |
| A2 | Your size | tapped Next | height + usual size; hidden "Preview error" click area |
| A3 | Photo consent | tapped Next | "Start my first try-on" opens C1; Skip opens B1 |
| A4 | Size error | entered a height outside 120–220 cm | error banner on the size card |
| A5 | Sign up | tapped Create an account, or tried to save a look / open the profile while signed out | name, email or phone, password, terms; Skip for now |
| A6 | Log in | tapped Log in on A5 or Sign In in the menu | sets signedIn |
| A7 | Verify code | tapped Create account or Send code | 6-digit code, resend timer |
| A8 | Sign-in error | entered a wrong email, phone or password | red password field, Try again / Forgot password? |
| A9 | Forgot password | tapped Forgot password? | Send code goes to A7 |
| A10 | Set new password | confirmed the code from Forgot password | Save password / Not now |
| B1 | Home | finished onboarding, skipped sign-up, logged out, or tapped the logo | |
| B2 | Product | tapped View, a product card or Buy again | |
| B3 | Cart | tapped Add to cart | |
| B4 | Checkout | tapped Checkout (guests allowed) | card or Kaspi QR, courier 1 500 ₸ or pickup |
| B5 | Order placed | payment went through | guests see a "Save this order to an account" card (opens A5) |
| B6 | Sold out | picked a sold-out size | |
| B7 | Size guide | tapped Size guide | |
| B8 | Empty cart | removed the last item | |
| B9 | Payment failed | the bank declined the card | |
| C1 | Upload photo | tapped Start my first try-on, Try it on or New try-on | |
| C2 | Fitting | uploaded a photo | moves to C3 after 2.5 s |
| C3 | Result | fitting finished | Save look checks signedIn |
| C4 | Camera | tapped Use camera | |
| C5 | No pose found | uploaded a photo with no body pose | |
| C6 | Add your clothes | tapped Add your own clothes | |
| C7 | File chosen | chose a JPG or PNG | |
| C8 | Wrong file | chose an unsupported file | |
| D1 | Saved looks | tapped the profile icon while signed in | |
| D2 | Account | tapped the Account tab | My orders and Log out buttons |
| D3 | Edit account | tapped Edit info | |
| D4 | Account saved | tapped Save changes | |
| D5 | Privacy | tapped the Privacy tab | |
| D6 | Delete data | tapped Delete all my data | confirming signs out |
| D7 | No looks yet | opened Saved looks with none saved | |
| D8 | Edit error | saved with an invalid email | |
| D9 | My orders | tapped My orders on Account | Track order / Buy again |
| D10 | Order details | tapped Track order | Placed → Packed → On the way → Delivered tracker |
| E1 | Menu | tapped the burger icon | overlay; "Sign In" opens A6 |
| E2 | Page not found | opened a broken link | |
| E3 | Loading | opened the app | prototype start; moves to A1 after 2.5 s |
| E4 | No connection | lost the internet connection | Try again / Saved looks |

## Sample data (keep identical everywhere)
Buyer Baimyshev Amankhan ("Amankhan B."), Almaty, +7 701 234 56 78, amankhan.b@example.com, born 14.03.2002, 175 cm, size M, member since 11.12.2026. Phantom Thief Hoodie, size M, 18 900 ₸; courier 1 500 ₸; total 20 400 ₸; order № 24-0318 on 12.12.2026, delivery to Abay Ave 10, apt 25 by 15.12.2026. Second order № 24-0207, Skull tee size L, 11 000 ₸, delivered.

## Character poses per screen (all-black poses on forms)
A5 pose-06 · A6 pose-11 · A7 pose-07 (holding a phone) · A8 pose-09 desktop, pose-06 phone · A9 pose-02 · A10 pose-08 desktop, pose-02 phone · E4 pose-01. Prefer poses with little white fill behind forms; put a sprite's flat cut edges behind a card or off the frame edge.

## Proposed product answers (user can change)
- Targets: 25% of try-on results lead to Add to cart; under 1 in 10 orders returned for the wrong size.
- Photos are deleted when the fitting ends, or within 24 h if the session is interrupted; measurements kept only while "Save my body measurements" is on.
- Guests get one Create account offer in the order confirmation email, no reminders.
- Font and art rights: still open (fine for a portfolio or fan project; a real shop needs a licence from Atlus or original art).
