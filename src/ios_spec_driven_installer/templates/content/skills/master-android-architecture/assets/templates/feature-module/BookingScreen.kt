package com.example.feature.booking

import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.ListItem
import androidx.compose.material3.Scaffold
import androidx.compose.material3.SnackbarHost
import androidx.compose.material3.SnackbarHostState
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.material3.pulltorefresh.PullToRefreshBox
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.ui.Modifier
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.tooling.preview.Preview
import androidx.hilt.navigation.compose.hiltViewModel
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import com.example.core.common.asString
import com.example.core.designsystem.AppTheme
import com.example.core.designsystem.EmptyState
import com.example.core.designsystem.ErrorState
import com.example.core.designsystem.LoadingState
import kotlinx.collections.immutable.persistentListOf

@Composable
fun BookingRoute(
    onOpenBooking: (String) -> Unit,
    viewModel: BookingViewModel = hiltViewModel(),
) {
    val state by viewModel.uiState.collectAsStateWithLifecycle()
    BookingScreen(
        state = state,
        onAction = { action ->
            if (action is BookingAction.Open) onOpenBooking(action.id) else viewModel.onAction(action)
        },
    )
}

@OptIn(ExperimentalMaterial3Api::class)
@Composable
internal fun BookingScreen(
    state: BookingUiState,
    onAction: (BookingAction) -> Unit,
    modifier: Modifier = Modifier,
) {
    val snackbar = remember { SnackbarHostState() }
    val message = (state as? BookingUiState.Success)?.userMessage?.asString()
    LaunchedEffect(message) {
        if (message != null) {
            snackbar.showSnackbar(message)
            onAction(BookingAction.MessageShown)
        }
    }

    Scaffold(modifier = modifier, snackbarHost = { SnackbarHost(snackbar) }) { padding ->
        when (state) {
            BookingUiState.Loading -> LoadingState(Modifier.fillMaxSize())
            is BookingUiState.Error -> ErrorState(
                message = state.message.asString(),
                onRetry = { onAction(BookingAction.Refresh) },
                modifier = Modifier.fillMaxSize(),
            )
            is BookingUiState.Success -> PullToRefreshBox(
                isRefreshing = state.isRefreshing,
                onRefresh = { onAction(BookingAction.Refresh) },
                modifier = Modifier.fillMaxSize(),
            ) {
                if (state.isEmpty) {
                    EmptyState(text = stringResource(R.string.booking_empty))
                } else {
                    LazyColumn(contentPadding = padding) {
                        items(state.items, key = { it.id }) { item ->
                            ListItem(
                                headlineContent = { Text(item.title) },
                                supportingContent = { Text(item.timeLabel) },
                                trailingContent = {
                                    TextButton(onClick = { onAction(BookingAction.Cancel(item.id)) }) {
                                        Text(stringResource(R.string.booking_cancel))
                                    }
                                },
                                modifier = Modifier
                                    .animateItem()
                                    .clickable { onAction(BookingAction.Open(item.id)) },
                            )
                        }
                    }
                }
            }
        }
    }
}

@Preview
@Composable
private fun BookingScreenPreview() = AppTheme {
    BookingScreen(
        state = BookingUiState.Success(
            items = persistentListOf(BookingItemUi("1", "Haircut", "10:00 12/11", isPendingSync = false)),
        ),
        onAction = {},
    )
}
