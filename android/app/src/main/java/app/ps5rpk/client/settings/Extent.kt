// SPDX-License-Identifier: LicenseRef-AGPL-3.0-only-OpenSSL
package app.ps5rpk.client.settings

internal class Extent {
    private var low = Float.POSITIVE_INFINITY
    private var high = Float.NEGATIVE_INFINITY
    private var last = Float.NaN
    fun add(value: Float) {
        if (!value.isFinite()) return
        low = minOf(low, value)
        high = maxOf(high, value)
        last = value
    }
    override fun toString() = if (last.isNaN()) "no samples" else "$low / $high / $last"
}
