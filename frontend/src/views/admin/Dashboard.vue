<template>
  <div class="admin-page">
    <el-page-header content="管理员后台首页" @back="$router.push('/')" />

    <el-card class="dashboard-card">
      <template #header>
        <div class="card-header">
          <span>系统数据概览</span>
          <el-button type="primary" @click="fetchDashboard">
            刷新数据
          </el-button>
        </div>
      </template>

      <el-row :gutter="20" v-loading="loading">
        <el-col :xs="24" :sm="12" :md="6">
          <el-card class="stat-card">
            <div class="stat-title">用户总数</div>
            <div class="stat-value">{{ dashboard.user_count }}</div>
            <div class="stat-desc">
              正常 {{ dashboard.normal_user_count }} / 禁用 {{ dashboard.disabled_user_count }}
            </div>
          </el-card>
        </el-col>

        <el-col :xs="24" :sm="12" :md="6">
          <el-card class="stat-card">
            <div class="stat-title">管理员数</div>
            <div class="stat-value">{{ dashboard.admin_count }}</div>
            <div class="stat-desc">系统后台管理账号</div>
          </el-card>
        </el-col>

        <el-col :xs="24" :sm="12" :md="6">
          <el-card class="stat-card">
            <div class="stat-title">商品总数</div>
            <div class="stat-value">{{ dashboard.product_count }}</div>
            <div class="stat-desc">
              在售 {{ dashboard.on_sale_product_count }} / 待审 {{ dashboard.pending_product_count }}
            </div>
          </el-card>
        </el-col>

        <el-col :xs="24" :sm="12" :md="6">
          <el-card class="stat-card">
            <div class="stat-title">订单总数</div>
            <div class="stat-value">{{ dashboard.order_count }}</div>
            <div class="stat-desc">
              已完成 {{ dashboard.completed_order_count }} / 待交易 {{ dashboard.pending_order_count }}
            </div>
          </el-card>
        </el-col>
      </el-row>

      <el-divider />

      <el-row :gutter="20">
        <el-col :xs="24" :md="12">
          <el-card class="detail-card">
            <template #header>
              <span>商品状态统计</span>
            </template>

            <el-descriptions :column="1" border>
              <el-descriptions-item label="待审核">
                {{ dashboard.pending_product_count }}
              </el-descriptions-item>
              <el-descriptions-item label="在售">
                {{ dashboard.on_sale_product_count }}
              </el-descriptions-item>
              <el-descriptions-item label="交易中">
                {{ dashboard.trading_product_count }}
              </el-descriptions-item>
              <el-descriptions-item label="已售出">
                {{ dashboard.sold_product_count }}
              </el-descriptions-item>
              <el-descriptions-item label="已驳回">
                {{ dashboard.rejected_product_count }}
              </el-descriptions-item>
              <el-descriptions-item label="已下架">
                {{ dashboard.off_shelf_product_count }}
              </el-descriptions-item>
            </el-descriptions>
          </el-card>
        </el-col>

        <el-col :xs="24" :md="12">
          <el-card class="detail-card">
            <template #header>
              <span>系统模块统计</span>
            </template>

            <el-descriptions :column="1" border>
              <el-descriptions-item label="分类数量">
                {{ dashboard.category_count }}
              </el-descriptions-item>
              <el-descriptions-item label="收藏数量">
                {{ dashboard.favorite_count }}
              </el-descriptions-item>
              <el-descriptions-item label="留言数量">
                {{ dashboard.message_count }}
              </el-descriptions-item>
              <el-descriptions-item label="待交易订单">
                {{ dashboard.pending_order_count }}
              </el-descriptions-item>
              <el-descriptions-item label="已完成订单">
                {{ dashboard.completed_order_count }}
              </el-descriptions-item>
              <el-descriptions-item label="已取消订单">
                {{ dashboard.cancelled_order_count }}
              </el-descriptions-item>
            </el-descriptions>
          </el-card>
        </el-col>
      </el-row>

      <el-divider />

      <div class="quick-actions">
        <el-button type="warning" @click="$router.push('/admin/products')">
          商品审核管理
        </el-button>
        <el-button type="primary" @click="$router.push('/admin/users')">
          用户管理
        </el-button>
        <el-button type="success" @click="$router.push('/admin/categories')">
          分类管理
        </el-button>
        <el-button @click="$router.push('/')">
          返回前台首页
        </el-button>
      </div>
    </el-card>
  </div>
</template>

<script setup>
import { onMounted, reactive, ref } from 'vue'
import { getAdminDashboardApi } from '../../api/admin'

const loading = ref(false)

const dashboard = reactive({
  user_count: 0,
  normal_user_count: 0,
  disabled_user_count: 0,
  admin_count: 0,

  category_count: 0,

  product_count: 0,
  pending_product_count: 0,
  on_sale_product_count: 0,
  trading_product_count: 0,
  sold_product_count: 0,
  rejected_product_count: 0,
  off_shelf_product_count: 0,

  order_count: 0,
  pending_order_count: 0,
  completed_order_count: 0,
  cancelled_order_count: 0,

  favorite_count: 0,
  message_count: 0
})

const fetchDashboard = async () => {
  loading.value = true

  try {
    const res = await getAdminDashboardApi()
    Object.assign(dashboard, res)
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  fetchDashboard()
})
</script>

<style scoped>
.admin-page {
  max-width: 1200px;
  margin: 0 auto;
  padding: 24px;
}

.dashboard-card {
  margin-top: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.stat-card {
  margin-bottom: 20px;
}

.stat-title {
  color: #666;
  font-size: 14px;
}

.stat-value {
  font-size: 34px;
  font-weight: bold;
  margin: 12px 0;
  color: #1f2937;
}

.stat-desc {
  color: #999;
  font-size: 13px;
}

.detail-card {
  margin-bottom: 20px;
}

.quick-actions {
  display: flex;
  gap: 12px;
  flex-wrap: wrap;
}
</style>