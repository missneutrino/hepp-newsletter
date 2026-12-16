SHARED COMMITTEE PROFILES

One profile file per committee member, made with the committee profile
form (form/profile.html).  The form's zip already has the right folders:
unzip it in the main hepp-newsletter folder and the .tex file lands here,
with the photos in committee/img/.

In an issue's issue.tex:
  \committeefrom{jane-smith}     adds Jane to the committee list
                                 (role, name and institution only)
  \input{committee/jane-smith}   posts Jane's profile on Instagram
                                 (and in the A4 newsletter too if the
                                 profile has 'fullintro')

When someone's details change, edit their file here (or ask them to fill
in the form again).  Every issue uses the current version of the file,
so rebuilding an old issue shows the current details.
