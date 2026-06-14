<template>
  <div class="orders-page">
    <el-page-header content="我的订单" @back="$router.push('/')" />

    <el-card class="orders-card">
      <template #header>
        <div class="card-header">
          <span>订单管理</span>
          <el-button @click="fetchOrders">刷新</el-button>
        </div>
      </template>

      <el-tabs v-model="activeTab" @tab-change="fetchOrders">
        <el-tab-pane label="我买到的" name="buy">
          <el-table
            v-loading="loading"
            :data="buyOrders"
            border
            style="width: 100%"
          >
            <el-table-column prop="id" label="订单ID" width="90" />
            <el-table-column prop="product_id" label="商品ID" width="90" />
            <el-table-column prop="seller_id" label="卖家ID" width="90" />

            <el-table-column label="价格" width="120">
              <template #default="{ row }">
                <span class="price">￥{{ row.price }}</span>
              </template>
            </el-table-column>

            <el-table-column label="状态" width="120">
              <template #default="{ row }">
                <el-tag :type="getStatusType(row.status)">
                  {{ getStatusText(row.status) }}
                </el-tag>
              </template>
            </el-table-column>

            <el-table-column label="创建时间" min-width="180">
              <template #default="{ row }">
                {{ formatTime(row.created_at) }}
              </template>
            </el-table-column>

            <el-table-column label="操作" width="240" fixed="right">
              <template #default="{ row }">
                <el-button
                  size="small"
                  @click="$router.push(`/products/${row.product_id}`)"
                >
                  查看商品
                </el-button>

                <el-button
                  v-if="row.status === 'pending'"
                  size="small"
                  type="success"
                  @click="handleComplete(row.id)"
                >
                  确认完成
                </el-button>

                <el-button
                  v-if="row.status === 'pending'"
                  size="small"
                  type="danger"
                  plain
                  @click="handleCancel(row.id)"
                >
                  取消
                </el-button>
              </template>
            </el-table-column>
          </el-table>

          <el-empty
            v-if="!loading && buyOrders.length === 0"
            description="暂无购买订单"
          />
        </el-tab-pane>

        <el-tab-pane label="我卖出的" name="sell">
          <el-table
            v-loading="loading"
            :data="sellOrders"
            border
            style="width: 100%"
          >
            <el-table-column prop="id" label="订单ID" width="90" />
            <el-table-column prop="product_id" label="商品ID" width="90" />
            <el-table-column prop="buyer_id" label="买家ID" width="90" />

            <el-table-column label="价格" width="120">
              <template #default="{ row }">
                <span class="price">￥{{ row.price }}</span>
              </template>
            </el-table-column>

            <el-table-column label="状态" width="120">
              <template #default="{ row }">
                <el-tag :type="getStatusType(row.status)">
                  {{ getStatusText(row.status) }}
                </el-tag>
              </template>
            </el-table-column>

            <el-table-column label="创建时间" min-width="180">
              <template #default="{ row }">
                {{ formatTime(row.created_at) }}
              </template>
            </el-table-column>

            <el-table-column label="操作" width="160" fixed="right">
              <template #default="{ row }">
                <el-button
                  size="small"
                  @click="$router.push(`/products/${row.product_id}`)"
                >
                  查看商品
                </el-button>
              </template>
            </el-table-column>
          </el-table>

          <el-empty
            v-if="!loading && sellOrders.length === 0"
            description="暂无出售订单"
          />
        </el-tab-pane>
      </el-tabs>
    </el-card>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'

import {
  cancelOrderApi,
  completeOrderApi,
  getBuyOrdersApi,
  getSellOrdersApi
} from '../api/order'

const activeTab = ref('buy')
const loading = ref(false)

const buyOrders = ref([])
const sellOrders = ref([])

const formatTime = time => {
  if (!time) return ''
  return new Date(time).toLocaleString()
}

const getStatusText = status => {
  const map = {
    pending: '待交易',
    completed: '已完成',
    cancelled: '已取消'
  }

  return map[status] || status
}

const getStatusType = status => {
  const map = {
    pending: 'warning',
    completed: 'success',
    cancelled: 'info'
  }

  return map[status] || ''
}

const fetchOrders = async () => {
  loading.value = true

  try {
    if (activeTab.value === 'buy') {
      buyOrders.value = await getBuyOrdersApi()
    } else {
      sellOrders.value = await getSellOrdersApi()
    }
  } finally {
    loading.value = false
  }
}

const handleCancel = async orderId => {
  await ElMessageBox.confirm(
    '确定要取消该订单吗？取消后商品会重新变为在售状态。',
    '取消订单',
    {
      type: 'warning'
    }
  )

  await cancelOrderApi(orderId)
  ElMessage.success('订单已取消')
  fetchOrders()
}

const handleComplete = async orderId => {
  await ElMessageBox.confirm(
    '确认该订单已经完成交易吗？',
    '确认完成',
    {
      type: 'warning'
    }
  )

  await completeOrderApi(orderId)
  ElMessage.success('订单已完成')
  fetchOrders()
}

onMounted(() => {
  fetchOrders()
})
</script>

<style scoped>
.orders-page {
  max-width: 1100px;
  margin: 0 auto;
  padding: 24px;
}

.orders-card {
  margin-top: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.price {
  color: #f56c6c;
  font-weight: bold;
}
</style>