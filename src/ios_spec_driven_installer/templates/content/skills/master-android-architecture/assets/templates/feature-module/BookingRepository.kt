package com.example.core.data

import com.example.core.common.Dispatcher
import com.example.core.common.AppDispatchers.IO
import com.example.core.common.runCatchingCancellable
import com.example.core.database.BookingDao
import com.example.core.database.SyncStatus
import com.example.core.model.Booking
import com.example.core.network.BookingNetworkDataSource
import kotlinx.coroutines.CoroutineDispatcher
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.map
import kotlinx.coroutines.withContext
import javax.inject.Inject

interface BookingRepository {
    fun observeBookings(): Flow<List<Booking>>
    suspend fun sync(): Result<Unit>
    suspend fun cancel(id: String): Result<Unit>
}

internal class OfflineFirstBookingRepository @Inject constructor(
    private val dao: BookingDao,
    private val network: BookingNetworkDataSource,
    private val syncScheduler: SyncScheduler,
    @Dispatcher(IO) private val io: CoroutineDispatcher,
) : BookingRepository {

    override fun observeBookings(): Flow<List<Booking>> =
        dao.observeActive().map { list -> list.map { it.asExternal() } }

    override suspend fun sync(): Result<Unit> = withContext(io) {
        runCatchingCancellable {
            val remote = network.getBookings()
            dao.replaceSynced(remote.map { it.asEntity() })
        }
    }

    override suspend fun cancel(id: String): Result<Unit> = withContext(io) {
        runCatchingCancellable {
            dao.markCancelled(id, SyncStatus.PENDING)
            syncScheduler.requestSync()
        }
    }
}
