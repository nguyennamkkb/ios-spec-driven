package com.example.feature.booking

import com.example.core.common.UiText
import kotlinx.collections.immutable.ImmutableList
import kotlinx.collections.immutable.persistentListOf

data class BookingItemUi(
    val id: String,
    val title: String,
    val timeLabel: String,
    val isPendingSync: Boolean,
)

sealed interface BookingUiState {
    data object Loading : BookingUiState
    data class Success(
        val items: ImmutableList<BookingItemUi> = persistentListOf(),
        val isRefreshing: Boolean = false,
        val userMessage: UiText? = null,
    ) : BookingUiState {
        val isEmpty: Boolean get() = items.isEmpty()
    }
    data class Error(val message: UiText) : BookingUiState
}

sealed interface BookingAction {
    data object Refresh : BookingAction
    data class Cancel(val id: String) : BookingAction
    data class Open(val id: String) : BookingAction
    data object MessageShown : BookingAction
}
