<template>
  <div class="audit-page">
    <el-page-header content="商品审核管理" @back="$router.push('/admin')" />

    <el-card class="audit-card">
      <template #header>
        <div class="card-header">
          <span>商品列表</span>

          <div class="header-actions">
            <el-select
              v-model="statusFilter"
              placeholder="全部状态"
              clearable
              style="width: 160px"
              @change="fetchProducts"
            >
              <el-option label="待审核" value="pending" />
              <el-option label="在售" value="on_sale" />
              <el-option label="交易中" value="trading" />
              <el-option label="已售出" value="sold" />
              <el-option label="已驳回" value="rejected" />
              <el-option label="已下架" value="off_shelf" />
            </el-select>

            <el-button type="primary" @click="fetchProducts">
              刷新
            </el-button>
          </div>
        </div>
      </template>

      <el-table
        v-loading="loading"
        :data="products"
        border
        style="width: 100%"
      >
        <el-table-column label="图片" width="110">
          <template #default="{ row }">
            <el-image
              v-if="row.image_url"
              :src="getImageUrl(row.image_url)"
              fit="cover"
              class="product-image"
            >
              <template #error>
                <div class="image-placeholder">失败</div>
              </template>
            </el-image>

            <div v-else class="image-placeholder">
              无图
            </div>
          </template>
        </el-table-column>

        <el-table-column prop="id" label="ID" width="70" />

        <el-table-column label="商品信息" min-width="220">
          <template #default="{ row }">
            <div class="title">{{ row.title }}</div>
            <div class="desc">{{ row.description || '暂无描述' }}</div>
          </template>
        </el-table-column>

        <el-table-column prop="user_id" label="发布者ID" width="100" />
        <el-table-column prop="category_id" label="分类ID" width="90" />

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

        <el-table-column label="审核原因" min-width="160">
          <template #default="{ row }">
            {{ row.audit_reason || '-' }}
          </template>
        </el-table-column>

        <el-table-column label="发布时间" min-width="180">
          <template #default="{ row }">
            {{ formatTime(row.created_at) }}
          </template>
        </el-table-column>

        <el-table-column label="操作" width="270" fixed="right">
          <template #default="{ row }">
            <el-button
              v-if="row.status === 'on_sale'"
              size="small"
              @click="$router.push(`/products/${row.id}`)"
            >
              查看
            </el-button>

            <el-button
              v-if="row.status === 'pending' || row.status === 'rejected' || row.status === 'off_shelf'"
              size="small"
              type="success"
              @click="handleApprove(row)"
            >
              通过
            </el-button>

            <el-button
              v-if="row.status === 'pending' || row.status === 'on_sale'"
              size="small"
              type="danger"
              plain
              @click="openRejectDialog(row)"
            >
              驳回
            </el-button>
          </template>
        </el-table-column>
      </el-table>

      <el-empty
        v-if="!loading && products.length === 0"
        description="暂无商品数据"
      />
    </el-card>

    <el-dialog
      v-model="rejectDialogVisible"
      title="驳回商品"
      width="500px"
    >
      <el-form :model="rejectForm" label-width="90px">
        <el-form-item label="商品标题">
          <el-input v-model="rejectForm.title" disabled />
        </el-form-item>

        <el-form-item label="驳回原因">
          <el-input
            v-model="rejectForm.reason"
            type="textarea"
            :rows="4"
            maxlength="255"
            show-word-limit
            placeholder="请输入驳回原因，例如：商品描述不完整、图片不清晰等"
          />
        </el-form-item>
      </el-form>

      <template #footer>
        <el-button @click="rejectDialogVisible = false">
          取消
        </el-button>
        <el-button type="danger" @click="handleReject">
          确认驳回
        </el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { onMounted, reactive, ref } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'

import {
  approveProductApi,
  getAdminProductListApi,
  rejectProductApi
} from '../../api/product'

const loading = ref(false)
const products = ref([])
const statusFilter = ref('')

const rejectDialogVisible = ref(false)

const rejectForm = reactive({
  productId: null,
  title: '',
  reason: ''
})

const getImageUrl = imageUrl => {
  if (!imageUrl) return ''
  if (imageUrl.startsWith('http')) return imageUrl
  return 'http://127.0.0.1:8000' + imageUrl
}

const formatTime = time => {
  if (!time) return ''
  return new Date(time).toLocaleString()
}

const getStatusText = status => {
  const map = {
    pending: '待审核',
    on_sale: '在售',
    trading: '交易中',
    sold: '已售出',
    rejected: '已驳回',
    off_shelf: '已下架'
  }

  return map[status] || status
}

const getStatusType = status => {
  const map = {
    pending: 'warning',
    on_sale: 'success',
    trading: 'primary',
    sold: 'info',
    rejected: 'danger',
    off_shelf: 'info'
  }

  return map[status] || ''
}

const fetchProducts = async () => {
  loading.value = true

  try {
    const params = {}

    if (statusFilter.value) {
      params.status_filter = statusFilter.value
    }

    products.value = await getAdminProductListApi(params)
  } finally {
    loading.value = false
  }
}

const handleApprove = async row => {
  await ElMessageBox.confirm(
    `确定审核通过「${row.title}」吗？`,
    '审核通过',
    {
      type: 'warning'
    }
  )

  await approveProductApi(row.id)
  ElMessage.success('商品已审核通过')
  fetchProducts()
}

const openRejectDialog = row => {
  rejectForm.productId = row.id
  rejectForm.title = row.title
  rejectForm.reason = ''
  rejectDialogVisible.value = true
}

const handleReject = async () => {
  if (!rejectForm.reason.trim()) {
    ElMessage.warning('请输入驳回原因')
    return
  }

  await rejectProductApi(rejectForm.productId, {
    reason: rejectForm.reason.trim()
  })

  ElMessage.success('商品已驳回')
  rejectDialogVisible.value = false
  fetchProducts()
}

onMounted(() => {
  fetchProducts()
})
</script>

<style scoped>
.audit-page {
  max-width: 1250px;
  margin: 0 auto;
  padding: 24px;
}

.audit-card {
  margin-top: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.header-actions {
  display: flex;
  gap: 12px;
  align-items: center;
}

.product-image {
  width: 72px;
  height: 72px;
  border-radius: 6px;
}

.image-placeholder {
  width: 72px;
  height: 72px;
  border-radius: 6px;
  background: #eef0f3;
  color: #999;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 12px;
}

.title {
  font-weight: bold;
  color: #1f2937;
  margin-bottom: 6px;
}

.desc {
  color: #666;
  font-size: 13px;
  max-width: 320px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.price {
  color: #f56c6c;
  font-weight: bold;
}
</style>