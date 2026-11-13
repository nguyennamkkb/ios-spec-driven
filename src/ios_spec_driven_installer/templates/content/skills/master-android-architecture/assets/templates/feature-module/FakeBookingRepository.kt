package com.example.core.testing

import com.example.core.common.DataError
import com.example.core.common.DataException
import com.example.core.data.BookingRepository
import com.example.core.model.Booking
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.update

class FakeBookingRepository : BookingRepository {
    private val bookings = MutableStateFlow<List<Booking>>(emptyList())
    var syncError: DataError? = null
    var cancelError: DataError? = null
    var syncCount = 0; private set

    fun emit(list: List<Booking>) { bookings.value = list }

    override fun observeBookings(): Flow<List<Booking>> = bookings

    override suspend fun sync(): Result<Unit> {
        syncCount++
        return syncError?.let { Result.failure(DataException(it)) } ?: Result.success(Unit)
    }

    override suspend fun cancel(id: String): Result<Unit> {
        cancelError?.let { return Result.failure(DataException(it)) }
        bookings.update { list -> list.filterNot { it.id == id } }
        return Result.success(Unit)
    }
}
