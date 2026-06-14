<template>
  <div class="home-page">
    <el-container>
      <el-header class="header">
        <div class="logo" @click="$router.push('/')">
          校园二手交易系统
        </div>

        <div class="nav">
          <el-button text @click="$router.push('/')">首页</el-button>
          <el-button text @click="$router.push('/publish')">发布商品</el-button>
          <el-button text @click="$router.push('/my/products')">我的商品</el-button>
          <el-button text @click="$router.push('/my/orders')">我的订单</el-button>
          <el-button text @click="$router.push('/my/favorites')">我的收藏</el-button>
          <el-button
            v-if="userStore.isAdmin"
            text
            type="warning"
            @click="$router.push('/admin')"
          >
            后台管理
          </el-button>
        </div>

        <div class="user-area">
          <template v-if="userStore.isLogin">
            <span class="username">
              {{ userStore.user?.username }}
              <span v-if="userStore.isAdmin">（管理员）</span>
            </span>
            <el-button size="small" @click="$router.push('/profile')">个人中心</el-button>
            <el-button size="small" type="danger" plain @click="handleLogout">退出</el-button>
          </template>

          <template v-else>
            <el-button size="small" @click="$router.push('/login')">登录</el-button>
            <el-button size="small" type="primary" @click="$router.push('/register')">注册</el-button>
          </template>
        </div>
      </el-header>

      <el-main class="main">
        <el-card class="search-card">
          <el-form :inline="true" :model="queryForm">
            <el-form-item label="关键词">
              <el-input
                v-model="queryForm.keyword"
                placeholder="搜索商品名称"
                clearable
                style="width: 220px"
                @keyup.enter="fetchProducts"
              />
            </el-form-item>

            <el-form-item label="分类">
              <el-select
                v-model="queryForm.category_id"
                placeholder="全部分类"
                clearable
                style="width: 180px"
              >
                <el-option
                  v-for="item in categories"
                  :key="item.id"
                  :label="item.name"
                  :value="item.id"
                />
              </el-select>
            </el-form-item>

            <el-form-item label="排序">
              <el-select v-model="queryForm.sort" style="width: 160px">
                <el-option label="最新发布" value="new" />
                <el-option label="价格从低到高" value="price_asc" />
                <el-option label="价格从高到低" value="price_desc" />
              </el-select>
            </el-form-item>

            <el-form-item>
              <el-button type="primary" @click="fetchProducts">搜索</el-button>
              <el-button @click="resetSearch">重置</el-button>
            </el-form-item>
          </el-form>
        </el-card>

        <div class="section-title">
          <h2>在售商品</h2>
          <span>共 {{ products.length }} 件商品</span>
        </div>

        <el-empty v-if="!loading && products.length === 0" description="暂无在售商品" />

        <el-row v-else :gutter="20">
          <el-col
            v-for="product in products"
            :key="product.id"
            :xs="24"
            :sm="12"
            :md="8"
            :lg="6"
          >
            <el-card
              class="product-card"
              shadow="hover"
              @click="goDetail(product.id)"
            >
              <div class="image-box">
                <el-image
                  v-if="product.image_url"
                  :src="getImageUrl(product.image_url)"
                  fit="cover"
                  class="product-image"
                >
                  <template #error>
                    <div class="image-placeholder">图片加载失败</div>
                  </template>
                </el-image>

                <div v-else class="image-placeholder">
                  暂无图片
                </div>
              </div>

              <div class="product-info">
                <div class="title">{{ product.title }}</div>
                <div class="desc">{{ product.description || '暂无描述' }}</div>

                <div class="bottom">
                  <span class="price">￥{{ product.price }}</span>
                  <span class="status">在售</span>
                </div>
              </div>
            </el-card>
          </el-col>
        </el-row>
      </el-main>
    </el-container>
  </div>
</template>

<script setup>
import { onMounted, reactive, ref } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { useUserStore } from '../store/user'
import { getProductListApi } from '../api/product'
import { getCategoryListApi } from '../api/category'

const router = useRouter()
const userStore = useUserStore()

const loading = ref(false)
const products = ref([])
const categories = ref([])

const queryForm = reactive({
  keyword: '',
  category_id: '',
  sort: 'new'
})

const getImageUrl = imageUrl => {
  if (!imageUrl) return ''
  if (imageUrl.startsWith('http')) return imageUrl
  return 'http://127.0.0.1:8000' + imageUrl
}

const fetchCategories = async () => {
  categories.value = await getCategoryListApi()
}

const fetchProducts = async () => {
  loading.value = true

  try {
    const params = {
      sort: queryForm.sort
    }

    if (queryForm.keyword) {
      params.keyword = queryForm.keyword
    }

    if (queryForm.category_id) {
      params.category_id = queryForm.category_id
    }

    products.value = await getProductListApi(params)
  } finally {
    loading.value = false
  }
}

const resetSearch = () => {
  queryForm.keyword = ''
  queryForm.category_id = ''
  queryForm.sort = 'new'
  fetchProducts()
}

const goDetail = productId => {
  router.push(`/products/${productId}`)
}

const handleLogout = () => {
  userStore.logout()
  ElMessage.success('已退出登录')
  router.push('/login')
}

onMounted(() => {
  fetchCategories()
  fetchProducts()
})
</script>

<style scoped>
.home-page {
  min-height: 100vh;
  background: #f5f7fa;
}

.header {
  height: 64px;
  background: #ffffff;
  border-bottom: 1px solid #e5e7eb;
  display: flex;
  align-items: center;
  padding: 0 32px;
}

.logo {
  font-size: 20px;
  font-weight: bold;
  color: #1f2937;
  cursor: pointer;
  margin-right: 30px;
  white-space: nowrap;
}

.nav {
  flex: 1;
  display: flex;
  align-items: center;
  gap: 4px;
}

.user-area {
  display: flex;
  align-items: center;
  gap: 10px;
}

.username {
  color: #333;
  font-size: 14px;
}

.main {
  max-width: 1200px;
  margin: 0 auto;
  width: 100%;
  padding: 24px;
}

.search-card {
  margin-bottom: 24px;
}

.section-title {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  margin: 10px 0 20px;
}

.section-title h2 {
  margin: 0;
  font-size: 22px;
  color: #1f2937;
}

.section-title span {
  color: #666;
  font-size: 14px;
}

.product-card {
  margin-bottom: 20px;
  cursor: pointer;
  transition: transform 0.2s;
}

.product-card:hover {
  transform: translateY(-4px);
}

.image-box {
  width: 100%;
  height: 180px;
  background: #f0f2f5;
  border-radius: 6px;
  overflow: hidden;
}

.product-image {
  width: 100%;
  height: 180px;
  display: block;
}

.image-placeholder {
  width: 100%;
  height: 180px;
  color: #999;
  background: #eef0f3;
  display: flex;
  align-items: center;
  justify-content: center;
}

.product-info {
  padding-top: 12px;
}

.title {
  font-size: 16px;
  font-weight: bold;
  color: #1f2937;
  margin-bottom: 8px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.desc {
  font-size: 13px;
  color: #666;
  height: 36px;
  line-height: 18px;
  overflow: hidden;
  margin-bottom: 12px;
}

.bottom {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.price {
  font-size: 18px;
  color: #f56c6c;
  font-weight: bold;
}

.status {
  font-size: 12px;
  color: #67c23a;
}
</style>