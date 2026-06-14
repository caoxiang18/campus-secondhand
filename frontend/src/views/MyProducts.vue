<template>
  <div class="my-products-page">
    <el-page-header content="我的商品" @back="$router.push('/')" />

    <el-card class="products-card">
      <template #header>
        <div class="card-header">
          <span>我发布的商品</span>
          <div>
            <el-button type="primary" @click="$router.push('/publish')">
              发布新商品
            </el-button>
            <el-button @click="fetchMyProducts">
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

        <el-table-column prop="id" label="ID" width="80" />

        <el-table-column label="商品标题" min-width="180">
          <template #default="{ row }">
            <div class="title">{{ row.title }}</div>
            <div class="desc">{{ row.description || '暂无描述' }}</div>
          </template>
        </el-table-column>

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

        <el-table-column label="审核原因" min-width="150">
          <template #default="{ row }">
            {{ row.audit_reason || '-' }}
          </template>
        </el-table-column>

        <el-table-column label="发布时间" min-width="180">
          <template #default="{ row }">
            {{ formatTime(row.created_at) }}
          </template>
        </el-table-column>

        <el-table-column label="操作" width="220" fixed="right">
          <template #default="{ row }">
            <el-button
              size="small"
              @click="goDetail(row)"
            >
              查看
            </el-button>

            <el-button
              v-if="canOffShelf(row)"
              size="small"
              type="danger"
              plain
              @click="handleOffShelf(row)"
            >
              下架
            </el-button>
          </template>
        </el-table-column>
      </el-table>

      <el-empty
        v-if="!loading && products.length === 0"
        description="你还没有发布商品"
      />
    </el-card>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'

import {
  getMyProductsApi,
  offShelfProductApi
} from '../api/product'

const loading = ref(false)
const products = ref([])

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

const canOffShelf = row => {
  return ['pending', 'on_sale', 'rejected'].includes(row.status)
}

const fetchMyProducts = async () => {
  loading.value = true

  try {
    products.value = await getMyProductsApi()
  } finally {
    loading.value = false
  }
}

const goDetail = row => {
  if (row.status === 'on_sale') {
    window.location.href = `/products/${row.id}`
  } else {
    ElMessage.info('只有在售商品可以进入公开详情页')
  }
}

const handleOffShelf = async row => {
  await ElMessageBox.confirm(
    `确定要下架「${row.title}」吗？`,
    '下架商品',
    {
      type: 'warning'
    }
  )

  await offShelfProductApi(row.id)
  ElMessage.success('商品已下架')
  fetchMyProducts()
}

onMounted(() => {
  fetchMyProducts()
})
</script>

<style scoped>
.my-products-page {
  max-width: 1200px;
  margin: 0 auto;
  padding: 24px;
}

.products-card {
  margin-top: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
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
  max-width: 280px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.price {
  color: #f56c6c;
  font-weight: bold;
}
</style>