<img src="logo.svg" width="96" height="96" alt="">

# Military Benefits Command Center

Created by **Jeffrey McConnell, SFC (Retired), US Army**

A free, unofficial dashboard for keeping a veteran's VA and military retirement benefits, family information and key dates in one place. It runs in your browser from a single HTML file. There's no account, and nothing you type is sent anywhere.

**[Open it now](https://asianguy-based.github.io/benefits-command-center-template/)**, or pick another way below.

![The Dashboard, Action Tracker and For My Family sections on a phone, filled in with a made-up sample family](benefits-dashboard-sample.png)

*Every name and rating in this picture is made up.*

## Pick one

**Save the blank template**
1. Open [benefits-dashboard-template.html](benefits-dashboard-template.html) and press the download button.
2. Open the downloaded file in a desktop browser.
3. Fill in My Info. Everything else updates from it.

**Put it on your phone like an app**
1. Open https://asianguy-based.github.io/benefits-command-center-template/ in Safari on an iPhone or iPad, or in Chrome on Android.
2. Open **New to this? Read me first** and press the install button for your phone. The app shows up as **Mil Benefits**, because phones cut off longer names.
3. Add your info in the app. It stays on that phone. An iPhone app keeps its own info apart from Safari, so bring over anything you already entered with an export and import.

**Have an AI build your own**
1. Copy everything in [benefits-dashboard-prompt.txt](benefits-dashboard-prompt.txt).
2. Paste it into an AI chat and answer its questions.
3. Your answers will be inside the file it makes, so don't share that file.

## What's in it

- **Dashboard:** your combined rating, monthly pay and what to look into next
- **My Info:** where you type everything
- **Rating Simulator:** what a changed rating does to the total
- **SMC Planner:** a check for extra monthly pay
- **Action Tracker:** a to-do list with VA forms and status
- **Meds & Secondary:** notes to take to your doctor and VSO
- **Benefits & Programs:** federal programs, and a place for your state's
- **For My Family:** first steps, phone numbers and deadlines if the veteran dies
- **Milestones:** dates that change benefits
- **Glossary:** plain-English definitions

It covers VA benefits, plus the military retirement pieces that go with them, like CRSC, SBP and TRICARE. It doesn't cover active-duty pay.

## What's new

**December 29, 2026**
- New name and logo: Military Benefits Command Center. Your saved info and old backups still work.
- You can install the dashboard as an app on iPhone, iPad and Android.
- A new law signed December 28 is covered: the Major Richard Star Take Care of America's Veterans Act. It affects medical retirees with combat-related disabilities, and some survivors.
- For My Family has fuller steps, including which payments a spouse may keep and how to hold a claim date.
- You can mark that you're paid at 100% for TDIU, and the pay estimates follow.
- Eight more benefits are listed, from the PACT Act to travel pay.
- It's easier to use with a keyboard, a screen reader, large text or dark mode, and the tables no longer scroll sideways on a phone.
- The VA figures and their **Update VA figures** button are now inside **New to this? Read me first** on the Dashboard.

**December 28, 2026**
- The Dashboard has an **Update VA figures** button. It refreshes every rate on the page at once: disability pay, dependents, SMC, DIC and Chapter 35. If the rates are more than a year old, a reminder shows at the top of every tab.
- The family page has a one-year clock for filing a DIC claim, so survivors don't lose back pay (suggested by a reader on Reddit).
- Ratings show the total before and after VA rounding, like "48% rounds up to 50%." The math was already rounding, but it wasn't easy to see (also suggested by a reader).

Already using an older copy? Export a backup from it, download the new template, and import the backup there. Copies from before this date don't have the button.

## Keep it private

- Never enter a Social Security number, VA file number, bank details or passwords.
- Your entries save in your browser, on that device only. On an iPhone, Safari can erase them after about a week without a visit, so install the app or export a backup.
- A backup is plain text, so keep it somewhere private.
- Don't post your filled-in dashboard or a backup file here, including in an issue.

## Accessibility

The page is built and tested against the [WCAG 2.2](https://www.w3.org/TR/WCAG22/) Level AA guidelines, with an automated checker (axe-core) on every section at phone and desktop sizes, in light and dark mode, and with checks by hand. Nobody has certified it. If something is hard to use, please open an issue, and leave out anything about you or your claim.

## Rates

VA pay rates change every December 1, and Chapter 35 changes every October 1. On the Dashboard, open **New to this? Read me first** and press **Update VA figures** to get the latest ones.

- The button downloads [rates.json](rates.json) from this page, because VA.gov doesn't let other pages read its tables directly. It sends nothing you typed and doesn't change your entries.
- A daily job here compares that file with VA.gov and saves new rates when VA posts them. If something on VA's pages looks off, it changes nothing and flags it for a person. The file shows when it was last compared.
- After a yearly change there can be a wait before VA posts the new rates and they show up here. The dashboard says so and links to VA's own tables. If your award letter shows a different amount, trust the letter.

## Share it, with credit

You're welcome to share, copy and change the template and the prompt. Keep this credit with them, and say if you changed something:

> Military Benefits Command Center by Jeffrey McConnell, SFC (Retired), US Army
> https://github.com/asianguy-based/benefits-command-center-template
> Licensed under CC BY 4.0

The full terms are in the [Creative Commons Attribution 4.0 license](https://creativecommons.org/licenses/by/4.0/). The credit doesn't mean that the creator endorses your version.

## Support

If this saved you some time, you can [buy Jeff a coffee](https://buymeacoffee.com/asianguy.based). It's optional, and everything here stays free either way.

## Please read

This is unofficial. It isn't made by, endorsed by or affiliated with the U.S. Department of Veterans Affairs or any government agency. The name and logo are its own and aren't used by any agency. The creator's rank and branch are for credit only and don't imply endorsement by the U.S. Army or the Department of Defense. It's informational only, not legal, medical or financial advice. Pay and ratings are estimates, so trust your award letter. An accredited VSO can check what applies to you for free: [find one on VA.gov](https://www.va.gov/get-help-from-accredited-representative/find-rep/).
