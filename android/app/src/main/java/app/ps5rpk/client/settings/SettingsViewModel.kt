// SPDX-License-Identifier: LicenseRef-AGPL-3.0-only-OpenSSL

package app.ps5rpk.client.settings

import androidx.lifecycle.ViewModel
import app.ps5rpk.client.common.AppDatabase
import app.ps5rpk.client.common.Preferences
import app.ps5rpk.client.common.ext.toLiveData

class SettingsViewModel(val database: AppDatabase, val preferences: Preferences): ViewModel()
{
	val registeredHostsCount = database.registeredHostDao().count().toLiveData()

	val bitrateAuto = preferences.bitrateAutoObservable.toLiveData()
}