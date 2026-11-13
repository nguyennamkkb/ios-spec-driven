package com.example.feature.booking

import androidx.navigation3.runtime.EntryProviderBuilder
import androidx.navigation3.runtime.NavKey
import androidx.navigation3.runtime.entry
import kotlinx.serialization.Serializable

@Serializable
data object BookingListKey : NavKey

fun EntryProviderBuilder<NavKey>.bookingEntries(
    onOpenBooking: (String) -> Unit,
) {
    entry<BookingListKey> {
        BookingRoute(onOpenBooking = onOpenBooking)
    }
}
