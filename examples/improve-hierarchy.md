# Example: improve visual hierarchy

**Request:** "Use feuix to improve the visual hierarchy of this page." (account settings)

**Tier:** component/page edit. **Modules:** visual-design.

**Before**

```html
<h1 style="font-size:36px">Account Settings</h1>
<p><b>Name:</b> Sam Rivera</p>
<p><b>Email:</b> sam@example.com</p>
<p><b>Plan:</b> Pro</p>
<button class="blue">Save</button> <button class="blue">Cancel</button> <button class="red big">Delete account</button>
```

Problems: title louder than content; every datum weighted the same; three loud buttons; destructive one loudest.

**After**

```html
<h1 class="page-title">Account settings</h1>
<section>
  <p class="name">Sam Rivera</p>
  <p class="muted">sam@example.com · Pro plan</p>
</section>
<div class="actions">
  <button class="btn-primary" type="submit" form="account">Save changes</button>
  <button class="btn-link" type="reset" form="account">Cancel</button>
</div>
<section class="danger-zone">
  <h2>Delete account</h2>
  <p class="muted">Removes your data permanently.</p>
  <button class="btn-link danger" type="button">Delete account</button>
</section>
```

**Decisions:** small title (it is a label); labels dropped where format identifies; one primary; destructive action quiet and separated, with a confirm dialog carrying the red primary button; larger space between sections than within.

**Not changed:** colors, fonts and behaviour. The existing form and handlers stay wired.
