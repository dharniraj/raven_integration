from __future__ import annotations

import frappe


def get_active_apps() -> list[str]:
	"""Apps active on this site, on any supported Frappe version.

	`frappe.get_active_apps()` only exists from Frappe 17 (develop). Frappe 16 has no
	notion of a disabled app, so every installed app is active there and
	`get_installed_apps()` gives the same answer. The attribute is looked up on each
	call so tests that patch `frappe.get_active_apps` keep working.
	"""
	fn = getattr(frappe, "get_active_apps", None)
	if fn is None:
		return frappe.get_installed_apps()
	return fn()


def raven_installed() -> bool:
	"""True if the Raven app is active on this site.

	Active, not merely installed: `bench disable-app raven` leaves the app in
	get_installed_apps() with its tables intact, and frappe itself switches to
	get_active_apps() to resolve hooks and to skip a disabled app's scheduled jobs.
	Anything else has the sweep adding and removing member rows in an app the site
	has turned off.
	"""
	return "raven" in get_active_apps()
