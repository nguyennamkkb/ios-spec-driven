package com.example.feature.booking

import com.example.core.common.DataError
import com.example.core.testing.FakeBookingRepository
import com.example.core.testing.MainDispatcherRule
import com.example.core.testing.sampleBooking
import com.google.common.truth.Truth.assertThat
import kotlinx.coroutines.flow.collect
import kotlinx.coroutines.launch
import kotlinx.coroutines.test.UnconfinedTestDispatcher
import kotlinx.coroutines.test.runTest
import org.junit.Before
import org.junit.Rule
import org.junit.Test

class BookingViewModelTest {
    @get:Rule val mainRule = MainDispatcherRule()

    private val repo = FakeBookingRepository()
    private lateinit var vm: BookingViewModel

    @Before fun setUp() { vm = BookingViewModel(repo) }

    @Test fun `with data, shows Success with the list`() = runTest {
        backgroundScope.launch(UnconfinedTestDispatcher(testScheduler)) { vm.uiState.collect() }
        repo.emit(listOf(sampleBooking(id = "1")))
        val state = vm.uiState.value as BookingUiState.Success
        assertThat(state.items.map { it.id }).containsExactly("1")
    }

    @Test fun `first load fails and there is no cache, shows Error`() = runTest {
        repo.syncError = DataError.NoConnection
        vm = BookingViewModel(repo)
        backgroundScope.launch(UnconfinedTestDispatcher(testScheduler)) { vm.uiState.collect() }
        assertThat(vm.uiState.value).isInstanceOf(BookingUiState.Error::class.java)
    }

    @Test fun `cancel failure keeps the list and shows a message`() = runTest {
        backgroundScope.launch(UnconfinedTestDispatcher(testScheduler)) { vm.uiState.collect() }
        repo.emit(listOf(sampleBooking(id = "1")))
        repo.cancelError = DataError.NoConnection
        vm.onAction(BookingAction.Cancel("1"))
        val state = vm.uiState.value as BookingUiState.Success
        assertThat(state.items).hasSize(1)
        assertThat(state.userMessage).isNotNull()
    }

    @Test fun `pull to refresh calls sync one more time`() = runTest {
        backgroundScope.launch(UnconfinedTestDispatcher(testScheduler)) { vm.uiState.collect() }
        val before = repo.syncCount
        vm.onAction(BookingAction.Refresh)
        assertThat(repo.syncCount).isEqualTo(before + 1)
    }
}
