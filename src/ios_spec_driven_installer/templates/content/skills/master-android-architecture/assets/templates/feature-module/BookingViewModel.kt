package com.example.feature.booking

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.example.core.common.UiText
import com.example.core.common.toUiText
import com.example.core.data.BookingRepository
import com.example.core.model.Booking
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.collections.immutable.toImmutableList
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.combine
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.flow.update
import kotlinx.coroutines.launch
import javax.inject.Inject

@HiltViewModel
class BookingViewModel @Inject constructor(
    private val repository: BookingRepository,
) : ViewModel() {

    private data class LocalState(
        val isRefreshing: Boolean = false,
        val userMessage: UiText? = null,
        val initialError: UiText? = null,
    )
    private val local = MutableStateFlow(LocalState())

    val uiState: StateFlow<BookingUiState> = combine(repository.observeBookings(), local) { bookings, l ->
        when {
            bookings.isEmpty() && l.initialError != null -> BookingUiState.Error(l.initialError)
            else -> BookingUiState.Success(
                items = bookings.map { it.toUi() }.toImmutableList(),
                isRefreshing = l.isRefreshing,
                userMessage = l.userMessage,
            )
        }
    }.stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), BookingUiState.Loading)

    init { refresh(initial = true) }

    fun onAction(action: BookingAction) {
        when (action) {
            BookingAction.Refresh -> refresh(initial = false)
            is BookingAction.Cancel -> cancel(action.id)
            BookingAction.MessageShown -> local.update { it.copy(userMessage = null) }
            is BookingAction.Open -> Unit
        }
    }

    private fun refresh(initial: Boolean) {
        if (local.value.isRefreshing) return
        viewModelScope.launch {
            local.update { it.copy(isRefreshing = true, initialError = null) }
            repository.sync().onFailure { e ->
                local.update {
                    if (initial) it.copy(initialError = e.toUiText()) else it.copy(userMessage = e.toUiText())
                }
            }
            local.update { it.copy(isRefreshing = false) }
        }
    }

    private fun cancel(id: String) = viewModelScope.launch {
        repository.cancel(id).onFailure { e -> local.update { it.copy(userMessage = e.toUiText()) } }
    }
}

private fun Booking.toUi() = BookingItemUi(
    id = id,
    title = serviceName,
    timeLabel = startTime.toString(),
    isPendingSync = isPendingSync,
)
