# Benefits Command Center

Created by **Jeffrey McConnell, SFC (Retired), US Army**

A free, unofficial dashboard for keeping a veteran's VA benefits, family information and key dates in one place. It's a single HTML file that runs in your browser. No account, no install, and nothing you type is sent anywhere.

![Sample dashboard with placeholder values](benefits-dashboard-sample.png)

*An early sample with placeholder values. The template looks a little different.*

## Pick one

**Use the blank template**
1. Open [benefits-dashboard-template.html](benefits-dashboard-template.html) and press the download button.
2. Open the downloaded file in a desktop browser.
3. Fill in the My Info tab. Everything else updates from it.

**Put it on your phone like an app**
1. Open https://asianguy-based.github.io/benefits-command-center-template/ in Safari on an iPhone or iPad, or in Chrome on Android.
2. Open **New to this? Read me first** and press the install button for your phone.
3. Add your info in the app. It stays on that phone. An iPhone app keeps its own info apart from Safari, so bring over anything you already entered with an export and import.

**Have an AI build your own**
1. Copy everything in [benefits-dashboard-prompt.txt](benefits-dashboard-prompt.txt).
2. Paste it into an AI chat and answer its questions.
3. Your answers will be inside the file it makes, so don't share that file.

## What's in it

Dashboard, rating simulator, SMC planner, action tracker, meds and secondary conditions, benefits and programs, a page for your family, milestones and a glossary.

## What's new

**December 29, 2026**
- You can install the dashboard as an app on iPhone, iPad and Android.
- The VA figures and their **Update VA figures** button are now inside **New to this? Read me first** on the Dashboard, and the footer is simpler.

**December 28, 2026**
- The Dashboard has an **Update VA figures** button. It refreshes every rate on the page at once: disability pay, dependents, SMC, DIC and Chapter 35. If the rates are more than a year old, a reminder shows at the top of every tab.
- The next two were suggested by readers on Reddit.
- The family page has a one-year clock for filing a DIC claim, so survivors don't lose back pay.
- Ratings show the total before and after VA rounding, like "48% rounds up to 50%". The math was already rounding, but it wasn't easy to see.

Already using an older copy? Export a backup from it, download the new template, and import the backup there. Copies from before this date don't have the button.

## Keep it private

- Never enter a Social Security number, VA file number, bank details or passwords.
- Your entries save in your browser. Export a backup now and then, and keep it somewhere private, because it's plain text.
- Don't post your filled-in dashboard or a backup file here, including in an issue.

## Rates

VA pay rates change every December 1, and Chapter 35 changes every October 1. On the Dashboard, open **New to this? Read me first** and press **Update VA figures** to get the latest ones.

- The button downloads [rates.json](rates.json) from this page, because VA.gov doesn't let other pages read its tables directly. It sends nothing you typed and doesn't change your entries.
- A daily job here compares that file with VA.gov and saves new rates when VA posts them. If something on VA's pages looks off, it changes nothing and flags it for a person. The file shows when it was last compared.
- After a yearly change there can be a wait before VA posts the new rates and they show up here. The dashboard says so and links to VA's own tables. If your award letter shows a different amount, trust the letter.

## Share it, with credit

You're welcome to share, copy and change the template and the prompt. Keep this credit with them, and say if you changed something:

> Benefits Command Center by Jeffrey McConnell, SFC (Retired), US Army
> https://github.com/asianguy-based/benefits-command-center-template
> Licensed under CC BY 4.0

The full terms are in the [Creative Commons Attribution 4.0 license](https://creativecommons.org/licenses/by/4.0/). The credit doesn't mean that the creator endorses your version.

## Support

If this saved you some time, you can [buy Jeff a coffee](https://buymeacoffee.com/asianguy.based). The template and the prompt stay free either way.

## Please read

This is unofficial. It isn't made by, endorsed by or affiliated with the U.S. Department of Veterans Affairs or any government agency. The creator's rank and branch are for credit only and don't imply endorsement by the U.S. Army or the Department of Defense. It's informational only, not legal, medical or financial advice. Pay and ratings are estimates, so trust your award letter. An accredited VSO can check what applies to you for free: [find one on VA.gov](https://www.va.gov/get-help-from-accredited-representative/find-rep/).
